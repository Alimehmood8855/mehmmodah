"""Prototype phase assignment: task scheduling in cloud computing.

This script creates:
1. A datacenter with 5 VMs and fixed MIPS/RAM values.
2. 100 random tasks with MI in range [15000, 55000].
3. Random task-to-VM allocation.
4. An Excel-compatible .xls mapping report.
"""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from pathlib import Path
from typing import List
from xml.sax.saxutils import escape


@dataclass(frozen=True)
class VirtualMachine:
    """Represents a VM available in the datacenter."""

    vm_id: str
    mips: int
    ram_mb: int = 512


@dataclass(frozen=True)
class Task:
    """Represents a schedulable cloud task."""

    task_id: str
    size_mi: int


@dataclass(frozen=True)
class TaskAllocation:
    """Represents a task mapped to a VM with estimated execution time."""

    task: Task
    vm: VirtualMachine

    @property
    def estimated_time_seconds(self) -> float:
        return self.task.size_mi / self.vm.mips


def build_datacenter() -> List[VirtualMachine]:
    """Create the required 5 VMs with specified MIPS and 512 MB RAM each."""
    vm_mips = [400, 440, 600, 800, 900]
    return [VirtualMachine(vm_id=f"VM{i + 1}", mips=mips) for i, mips in enumerate(vm_mips)]


def generate_random_tasks(count: int = 100, min_mi: int = 15000, max_mi: int = 55000) -> List[Task]:
    """Generate random tasks within the given MI range."""
    return [
        Task(task_id=f"T{i + 1}", size_mi=random.randint(min_mi, max_mi))
        for i in range(count)
    ]


def allocate_tasks_randomly(tasks: List[Task], vms: List[VirtualMachine]) -> List[TaskAllocation]:
    """Randomly assign each task to one VM from the datacenter."""
    return [TaskAllocation(task=task, vm=random.choice(vms)) for task in tasks]


def _spreadsheet_xml_table(rows: List[List[str]]) -> str:
    """Build an Excel 2003 XML (SpreadsheetML) table section from rows."""
    xml_rows = []
    for row in rows:
        cells = []
        for value in row:
            safe_val = escape(value)
            cells.append(
                f"<Cell><Data ss:Type=\"String\">{safe_val}</Data></Cell>"
            )
        xml_rows.append(f"<Row>{''.join(cells)}</Row>")
    return "\n".join(xml_rows)


def save_allocations_to_excel(allocations: List[TaskAllocation], output_path: Path) -> None:
    """Save task-to-VM mapping in an Excel-compatible .xls file.

    Uses SpreadsheetML so no third-party library is required.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    headers = ["Task ID", "Task Size (MI)", "VM ID", "VM MIPS", "VM RAM (MB)", "Estimated Time (s)"]
    rows: List[List[str]] = [headers]

    for allocation in allocations:
        rows.append(
            [
                allocation.task.task_id,
                str(allocation.task.size_mi),
                allocation.vm.vm_id,
                str(allocation.vm.mips),
                str(allocation.vm.ram_mb),
                f"{allocation.estimated_time_seconds:.2f}",
            ]
        )

    xml_content = f"""<?xml version=\"1.0\"?>
<?mso-application progid=\"Excel.Sheet\"?>
<Workbook xmlns=\"urn:schemas-microsoft-com:office:spreadsheet\"
 xmlns:o=\"urn:schemas-microsoft-com:office:office\"
 xmlns:x=\"urn:schemas-microsoft-com:office:excel\"
 xmlns:ss=\"urn:schemas-microsoft-com:office:spreadsheet\"
 xmlns:html=\"http://www.w3.org/TR/REC-html40\">
 <Worksheet ss:Name=\"TaskMapping\">
  <Table>
{_spreadsheet_xml_table(rows)}
  </Table>
 </Worksheet>
</Workbook>
"""

    output_path.write_text(xml_content, encoding="utf-8")


def run(seed: int | None, output_file: Path) -> List[TaskAllocation]:
    """Run the full prototype workflow and persist the mapping report."""
    if seed is not None:
        random.seed(seed)

    vms = build_datacenter()
    tasks = generate_random_tasks()
    allocations = allocate_tasks_randomly(tasks, vms)
    save_allocations_to_excel(allocations, output_file)
    return allocations


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Task Scheduling in Cloud Computing prototype")
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible task generation and allocation (default: 42)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("task_vm_mapping.xls"),
        help="Output Excel-compatible file path (default: task_vm_mapping.xls)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    allocations = run(seed=args.seed, output_file=args.output)
    print(f"Created {len(allocations)} random tasks and mapped them to 5 VMs.")
    print(f"Saved mapping to: {args.output}")


if __name__ == "__main__":
    main()

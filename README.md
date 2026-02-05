## Task Scheduling in Cloud Computing (Prototype)

This project implements the prototype phase assignment:

1. Create a datacenter with 5 virtual machines:
   - VM1: 400 MIPS
   - VM2: 440 MIPS
   - VM3: 600 MIPS
   - VM4: 800 MIPS
   - VM5: 900 MIPS
   - RAM for all VMs: 512 MB
2. Generate 100 random tasks with size 15000-55000 MI.
3. Randomly schedule tasks onto VMs.
4. Save task-to-VM mapping to an Excel-compatible file.

## Run

```bash
python3 task_scheduling_prototype.py
```

Optional arguments:

```bash
python3 task_scheduling_prototype.py --seed 42 --output task_vm_mapping.xls
```

The generated `.xls` file can be opened in Microsoft Excel / LibreOffice.

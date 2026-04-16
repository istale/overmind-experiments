# Overmind Delta Planner — Test Plan

## Project
**Overmind** | DarthSim/overmind v2.5.1

## Alpha Summary (ref)
- Overmind is a tmux-based Procfile process manager
- Key claims: tmux control mode solves output lagging, single-process restart, can-die mechanism, auto-restart
- Core question: Does tmux control mode actually preserve colors and prevent output lag vs file-based tools?

---

## Test Plan

### Claims to Test (from Alpha)

#### Claim 1: tmux control mode preserves colors and prevents output lag
**Test type**: Mock (logic + output verification)
**Purpose**: Verify that Overmind's tmux control mode actually captures process output with ANSI color codes intact and without the lagging seen in file-based redirection
**Limits**: This test uses local processes writing colored output, does not test network-based or high-frequency output scenarios

#### Claim 2: Single process restart does not affect other processes
**Test type**: Mock
**Purpose**: Verify that restarting one process (e.g., a "worker") does not stop/kill the "web" process
**Limits**: Tests within a single Overmind session only; does not test across daemonized instances

#### Claim 3: Formation/scaling (web=2,worker=3) correctly assigns ports
**Test type**: Mock
**Purpose**: Verify that when scaling processes, PORT and OVERMIND_PROCESS_<name>_PORT environment variables are set correctly
**Limits**: Tests port assignment logic only; does not test actual network connectivity

#### Claim 4: can-die mechanism allows specific processes to exit without stopping the stack
**Test type**: Mock
**Purpose**: Verify that processes marked as can-die can terminate without triggering Overmind to kill other processes
**Limits**: Tests process exit behavior only; does not verify auto-restart interplay

#### Claim 5: Dynamic Procfile generation — Python creates folders + scripts + Procfile
**Test type**: Mock
**Purpose**: Verify the user's use case: a Python script dynamically creates 3 folders each with a shell script that prints the current folder path, then generates a Procfile and starts Overmind. All 3 workers should be visible in `overmind status`.
**Limits**: Tests the complete workflow end-to-end; does not test error cases (e.g., missing permissions)

---

## Test Structure

### Directory
```
projects/overmind/experiments/delta_smoke_test/
├── Procfile.test          # Test Procfile with multiple process types
├── test_output.py         # Python script that prints colored output
├── test_loop.sh           # Shell script that runs in a loop (for restart test)
├── test_formation.py      # Script that prints env vars (for port test)
├── test_dynamic_folders.py # Python: creates 3 folders, each with shell script printing current path
├── run_tests.py           # Test runner that executes overmind commands and verifies output
└── README.md             # This file
```

### Test Scripts

**test_dynamic_folders.py**
- Creates 3 folders at `/tmp/overmind_test_workdir/worker{1,2,3}`
- Each folder contains `run.sh` that prints current working directory (`$(pwd)`)
- Generates a `Procfile` listing all 3 worker commands
- Prints folder path and Procfile contents
- Used for: end-to-end dynamic folder/script/Procfile workflow test

---

## Expected Verdict

| Claim | Expected |
|-------|----------|
| Color preservation | ANSI codes present in output (verified by regex scan) |
| Single restart isolation | "web" process output continues after worker restart |
| Port assignment | PORT=5000, OVERMIND_PROCESS_WEB_PORT=5000, etc. |
| Can-die behavior | assets process exits, web/worker continue |

---

## Execution Order

```
run_tests.py
    ├── start_overmind()     → spawns overmind in background
    ├── test_colors()        → captures output, checks ANSI codes
    ├── test_restart()       → restart worker, check web alive
    ├── test_stop()          → stop assets, check others alive  
    ├── test_formation()     → check env var assignments
    └── kill_overmind()      → cleanup
```

---

## Notes
- Requires `tmux` and `overmind` binaries in PATH
- Test runs locally in a tmp directory to avoid interfering with any real project
- Each sub-test is independent; failures are captured and reported

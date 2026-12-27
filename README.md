# South-hills

# Smart Street Light System for South Hills

## To Decrease Crime

### Problem
Street lights in South Hills are broken or off at night. Dark streets create dark spots where crime happens.

### Solution
A system that:
1. Turns lights ON automatically when it gets dark
2. Goes BRIGHTER (100%) when someone walks past, and DIMMER (40%) when no one is there
3. Lets residents REPORT a broken light instantly, so it can be fixed faster

### How It Works
- Each street light is an Object from the `StreetLight` Class
- It has: `light_id`, `street_name`, `is_broken`, `brightness`
- `check_night(is_dark, motion)` - checks if the light should be ON, OFF, or is BROKEN
- `report_broken()` - sets `is_broken = True` and sends a report to City of Joburg

### Streets Covered
- SH-01 - Klipriver Drive
- SH-02 - South Hills Main Road
- SH-03 - Rissik Street
- SH-04 - Loch Street

### How To Run It
```bash
python main.py

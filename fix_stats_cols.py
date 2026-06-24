import os
import re

directory = '/home/anon/PROJECTS/ekikai/lcms/core/templates/core'
files_to_fix = [
    'court_list.html',
    'casetype_list.html',
    'clientside_list.html',
    'policestation_list.html',
    'hearingpurpose_list.html',
    'expensetype_list.html'
]

for filename in files_to_fix:
    filepath = os.path.join(directory, filename)
    if not os.path.exists(filepath):
        continue
        
    with open(filepath, 'r') as f:
        content = f.read()
    
    # 1. Remove the "New This Month" / "New Types" / "New Courts" etc card
    # Usually it looks like:
    # <div class="col-md-3">
    #     ...
    #     <h6 class="mb-1">New This Month</h6>
    #     ...
    # </div>
    
    # Actually, a safer way is to just find the card that contains 'new' variables or 'New This Month' and remove the whole col-md-* block.
    # Let's split by '<div class="col-md-' and reconstruct.
    
    parts = re.split(r'(<div class="col-md-\d+">)', content)
    new_parts = [parts[0]]
    changed = False
    
    for i in range(1, len(parts), 2):
        col_tag = parts[i]
        block = parts[i+1]
        
        if 'New This Month' in block or 'Added This Month' in block or 'new_police_stations' in block or 'new_count' in block:
            changed = True
            # Skip this block entirely (it's the new card)
            # wait, `block` goes all the way to the next `<div class="col-md-` or end of string?
            # No, split just splits. But wait, `block` contains everything until the next `<div class="col-md-` !
            # That's a bad way to split because `block` might contain the end of the `row` and the start of the table!
            # We must be careful.
            pass
        else:
            new_parts.append(col_tag)
            new_parts.append(block)

    # Let's just use a simpler regex or manual edit.

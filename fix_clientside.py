import os
import re

filepath = '/home/anon/PROJECTS/ekikai/lcms/core/templates/core/clientside_list.html'

with open(filepath, 'r') as f:
    content = f.read()

# Replace col-md-3 with col-md-4
content = content.replace('col-md-3', 'col-md-4')

# Remove the New This Month card
# It starts at:
#         <div class="col-md-4">
#             <div class="card shadow-sm border-0">
#                 <div class="card-body d-flex align-items-center">
#                     <div class="bg-warning text-white rounded p-3 me-3">
#                         <i class="bi bi-plus-circle fs-4"></i>
#                     </div>
#                     <div>
#                         <h6 class="mb-1">New This Month</h6>

pattern = r'\s*<div class="col-md-4">\s*<div class="card shadow-sm border-0">\s*<div class="card-body d-flex align-items-center">\s*<div class="bg-warning text-white rounded p-3 me-3">\s*<i class="bi bi-plus-circle fs-4"></i>\s*</div>\s*<div>\s*<h6 class="mb-1">New This Month</h6>.*?</div>\s*</div>\s*</div>\s*</div>'

content = re.sub(pattern, '', content, flags=re.DOTALL)

with open(filepath, 'w') as f:
    f.write(content)



file_path = 'c:/Users/marim/Music/New folder/style.css'

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Lines are 0-indexed in Python list
# We want to keep lines 1-642 (indices 0-641)
# And lines 817-end (indices 816-end)
# Let's verify the content at the boundaries

print(f"Line 641 (index 640): {lines[640]}") # Should be "            }\n"
print(f"Line 642 (index 641): {lines[641]}") # Should be "\n"
print(f"Line 643 (index 642): {lines[642]}") # Should be "            .message.user {\n"

print(f"Line 816 (index 815): {lines[815]}") # Should be "            }\n" (closing select)
print(f"Line 817 (index 816): {lines[816]}") # Should be "\n"
print(f"Line 818 (index 817): {lines[817]}") # Should be "            /* Mobile Responsiveness */\n"

# The duplicate block starts at line 643 (index 642)
# And ends at line 816 (index 815)
# So we want to keep up to index 641 (inclusive)
# And resume from index 816 (inclusive)

new_lines = lines[:642] + lines[816:]

with open(file_path, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Successfully removed duplicate CSS block.")

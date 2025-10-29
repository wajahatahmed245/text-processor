def generate_love_message(extra_e_count):
    # Generate the string with extended "love"
    love_string = f" {' muah ' * extra_e_count} "
    return love_string

# Example usage
extra_e = 10000  # Replace this with the number of extra 'e's you want
message = generate_love_message(extra_e)
print(message)



chai_type = "Ginger chai "
custmor_nmae = "priya"
print(f"order for {custmor_nmae} : {chai_type} please !")

# String Slicing

chai_description = "Aromatic and Bold more"
print(f"first word : {chai_description[:8:]}")
print(f"Last word: {chai_description [-4:]}")
print(f"Last word : {chai_description[::-1]}")

# Encoding and Decoding

label_text = "chai Special "
ecoded_label = label_text.encode("utf-8")
print(f"Non Encoded label : {label_text}")
print(f"Encoded label : {ecoded_label}")
decoded_label = ecoded_label.decode("utf-8")
print(f"Decoded label : {decoded_label}")
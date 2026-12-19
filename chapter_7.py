masala_spices = ("cardamom" , "cloves" , "cinnamon" )
(spicel , spice2 , spice3) = masala_spices 

print("Main masala spices : {spice1}, {spice2}, {spice3}")

ginger_ratio , cadramom_ratio = 2 , 1 
print(f"Ratio is G : {ginger_ratio } and c :{cadramom_ratio} ")
ginger_ratio, cadramom_ratio = cadramom_ratio , ginger_ratio 

# membership

print(f"Is cinnamon  in masala spices ? {'cinnamon' in masala_spices}")
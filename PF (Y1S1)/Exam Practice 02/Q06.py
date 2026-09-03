tot_boxes = 0
tot_ice_creams = 0
freezer = 1

while freezer <= 4:
    box = 1
    while box <= 6:
        ice_cream = 1
        while ice_cream <= 20:
            tot_boxes = tot_boxes + 1
            tot_ice_creams = tot_ice_creams + 20
            box = box + 1
    freezer = freezer + 1

print("Total Boxes:",tot_boxes)
print("Total Ice creams:",tot_ice_creams)
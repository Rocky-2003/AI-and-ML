name = input("what is your name? ")
# if name == "Rocky":
#   print("Bass Badshahpur")
# elif name == "Deepak":
#   print("Bass Badshahpur")
# elif name == "sangeeta":
#   print("Bass Badshahpur")
# elif name =="Anku":
#   print("Sisai")
# else:
#   print("Who?")
  

# match name:
#   case "Rocky":
#     print("Bass Badhshapur")
#   case "Deepak":
#     print("Bass Badshahpur")
#   case "Sangeeta":
#     print("Bass Badshahpur")
#   case "Anku":
#     print("Sisai")
#   case _:
#     print("Who?")





match name:
  case "Rocky" | "Deepak" | "Sangeeta":
    print("Bass Badhshapur")
  
  case "Anku":
    print("Sisai")
  case _:
    print("Who?")





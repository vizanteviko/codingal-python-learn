name = input("Enter your name:")
gadget = input("Enter your favourite gadget:")

agent_no = 7
speed_rating = 9.5
mission_count = 2
height_M = 1.8
is_active = True

print("Name: ",name,"type: ",type(name))
print("Gadget: ",gadget,"type: ",type(gadget))
print("Agent no: ",agent_no,"type: ",type(agent_no))
print("Speed rating: ",name,"type: ",type(name))
# print("Name: ",name,"type: ",type(name))
# print("Name: ",name,"type: ",type(name))
# print("Name: ",name,"type: ",type(name))


agent_no_text = str(agent_no)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
is_active_text = str(is_active)
print("Agent no. text: ",agent_no_text,"type: ",type(agent_no_text))
# print("Agent no. text: ",agent_no_text,"type: ",type(agent_no_text))
# print("Agent no. text: ",agent_no_text,"type: ",type(agent_no_text))
# print("Agent no. text: ",agent_no_text,"type: ",type(agent_no_text))

first_3 = name[0:3]
last_letter = name[-1:]
code_name = first_3+last_letter
print (code_name)
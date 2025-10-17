example_object_list = [
    [0, 'coffee machine', 'a black coffee machine with a white and brown coffee cup on the left side',[-8.658516063956556,0.7185416534840959,64.61150975079991]],
    [1, 'chair', 'a black office chair with a silver pole in the middle of it.',[2,6,7]], # 5
    [2, 'chair', 'a black rolling office chair with a silver metal frame and black wheels.',[17,9,2]],
    [3, 'chair', 'a black rolling office chair that is facing left.',[21,-2,3]],
    [4, 'chair', 'a gray metal chair with a gray metal pole in the middle of it.',[-4,7,4]],
    [5, 'chair', 'the back of a black office chair placed on a brown hardwood',[-12,23,2]], # 4
    [6, 'chair', 'a black office chair that is facing right.',[5,7,6]], # 1
    [7, 'chair', 'a black office chair placed on a brown wooden floor.',[-4.3,0,10]], # 3
    [8, 'chair', 'a black leather office chair that is facing forward.',[0.1,4.5,-8.9]],
    [9, 'chair', 'a black leather office chair with a silver metal base and black wheels.',[3.0,11.7,0.9]],
    [10, 'chair', 'a black office chair with a silver metal base and black wheels.',[2.0,-2.1,3.4]],
    [11, 'chair', 'the back of a black office chair.',[1,9,2]], # 2
    [12, 'chair', 'three black leather office chairs placed side by side.',[1,-9.1,3.1]], # 6
]
example_obj_list1 = [['0', 'car', 'The car is a sedan, black, made of metal...', [0.39874653699865803, 1.0818803449540486, 33.582481833794375]],
					 ['1', 'car', 'The car is a sedan, silver, metallic...', [8.613463776993814, 0.8119654275868079, 26.618444527439042]],
					 ['6', 'car', 'The car in the image is a sedan, dark red...', [-10.862655416998262, 1.556019710747416, 21.85950700262106]],
					 ['7', 'car', 'The car in the image is a sedan, white...', [-5.514010387234251, 1.3501048645547573, 39.50120299313449]],
					 ['8', 'car', 'The car is a sedan, black, made of metal...', [15.495047819332573, 0.5486788328699722, 26.615244953903563]],
					 ['11', 'car', 'The car is a sedan, white, made of metal...', [-10.590978239244537, 1.527420863092839, 39.741272704503]],
					 ['16', 'car', 'The car is a sedan, black, made of metal...', [-11.731251129577538, 1.8264429294882396, 69.84927656625668]]] 

example_obj_list_dino_1 = [['0','car',"The car in the image is a sedan, black, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car has a rearview mirror, windshield wipers, and a license plate.",[707.75, 491.75]],
['1','car',"The car is a black SUV, made of metal, with a boxy shape. It has four doors, four wheels, and a roof rack. The car's windows are tinted, and it appears to be parked on a street with buildings in the background.",[174.15625, 506.0]],
['2','car','The car in the image is a sedan, beige in color, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car has wheels for movement on the road.',[41.4385986328125, 517.375]],
['4','car','The car is a sedan, black, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads and has wheels for movement.',[790.25, 463.125]],
['7','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has wheels for movement, and can be parked.',[864.75, 460.625]],
['10','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has wheels for movement, and features a steering wheel for control.',[525.5, 482.25]],
['11','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has wheels for movement, and features a steering wheel for control.',[554.25, 479.5]],
['13','car','The car in the image is a sedan, white, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car can be driven on roads, has windows for visibility, and features a steering wheel for control.',[587.5, 473.875]],
['17','car','The car is a sedan, black, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has wheels for movement, and can be parked.',[615.25, 471.25]]]

example_obj_list_dino_2 = [['2','truck','The truck is a delivery van, white, made of metal, rectangular in shape. It has a boxy design with a flatbed at the back for transporting goods. The truck has windows along its sides and a front grille. Affordances include the ability to transport various items and deliver packages.',[273.125, 495.125]],
['8','truck','The truck is a delivery van, white, made of metal, rectangular in shape. It has a boxy design with a large front window and a smaller rear window. The truck has two wheels visible, indicating it is likely a cargo van designed for transporting goods. Affordances include the ability to carry and deliver packages or goods.',[273.1875, 495.125]],
['10','truck','The truck is a large commercial vehicle, primarily white with some black accents. It appears to be made of metal, likely steel or aluminum, given its robust structure. The shape of the truck is rectangular, typical for cargo vehicles, with a flatbed at the back designed for transporting goods. Affordances include the ability to carry heavy loads and transport various types of cargo. The truck has multiple windows along its sides, providing visibility for the driver and passengers inside.',[658.75, 472.875]],
['14','truck','The truck is a large commercial vehicle, primarily white with some black accents. It appears to be made of metal, likely steel or aluminum, given its robust structure. The shape of the truck is rectangular, typical for cargo vehicles, with a flatbed at the back designed for transporting goods. Affordances include the ability to carry heavy loads and transport various types of cargo. The truck has multiple windows along its sides, providing visibility for the driver and passengers inside.',[658.75, 472.875]]]

example_obj_list_dino_3 = [['0','car','The car in the image is a sedan, black, made of metal, with a sleek and aerodynamic shape. It has four doors, four wheels, and a roof that slopes slightly upwards. The car appears to be a modern model with a smooth finish and possibly equipped with advanced features such as LED headlights and alloy wheels.',[468.125, 519.875]],
['1','car','The car is a sedan, black, made of metal, with a rectangular shape. It has four doors, windows, and wheels. The car can be driven on roads and has a roof for protection from the elements.',[859.25, 491.875]],
['2','car','The vehicle in the image is a Toyota 4Runner, which is an SUV (Sport Utility Vehicle). It appears to be silver or light gray in color. The body of the vehicle is made of metal, likely aluminum or steel, given its reflective surface. The shape of the 4Runner is boxy and robust, typical for an SUV, with a high ground clearance and a large cargo area at the back. Affordances include the ability to carry passengers and luggage comfortably, as well as the capability to handle off-road conditions due to its rugged design.',[1282.0, 498.375]],
['3','car','The car is a sedan, black, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car can be driven on roads, has a steering wheel for controlling its direction, and a windshield for visibility.',[901.0, 487.75]],
['5','car',"The car is a sports car, black, made of carbon fiber, with a sleek and aerodynamic shape. It has four doors, two front wheels, and two rear wheels. The car has a low profile, indicating it is designed for high performance and speed. It features a large, open-topped roof, allowing for an unobstructed view of the road ahead. The car also has a set of side mirrors on each door, providing the driver with a clear view of the surroundings. The car's design suggests it is built for speed and agility, making it suitable for both everyday driving and high-speed racing.",[1180.5, 500.125]],
['6','car','The car in the image is a minivan, white, made of metal, and has a rectangular shape with rounded edges. It has four doors, windows on all sides, and a roof rack. The car has four wheels and a front grille. It appears to be parked in a row with other similar vehicles.',[1079.0, 491.5]],
['7','car','The car in the image is a sedan, white, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car has a front grille, headlights, and a rear bumper. It appears to be a modern model with a sleek design.',[572.0, 510.375]],
['8','car','The car in the image is a sedan, black, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car has windows that can be opened or closed, and it likely has a steering wheel for driving. The car also has a front grille and rear lights.',[965.25, 484.875]],
['11','car','The car is a SUV, black, made of metal, with a boxy shape. It has four doors, four wheels, and a roof rack. The car has a modern design with sleek lines and a large front grille. It appears to be parked on a paved surface, possibly in an urban area.',[1465.0, 509.375]],
['13','car','The car is an SUV, white, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof rack. The car has a rearview mirror, a windshield, and a license plate.',[1309.5, 510.75]],
['15','car','The car is a sedan, black, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car can be driven on roads, has windows for visibility, and features a steering wheel for control.',[537.125, 512.125]],
['21','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has wheels for movement, and can be parked.',[1051.5, 483.5]],
['23','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, windows, and a roof. The car can be driven on roads, has a steering wheel for control, and a set of wheels for movement.',[1140.0, 489.75]],
['25','car','The car in the image is a SUV, silver in color, made of metal, with a boxy shape. It has four doors, four wheels, and a roof rack. The car appears to be parked on a street, and it has a spare tire mounted on the back.',[1194.5, 498.0]],
['29','car','The car is a sedan, white, made of metal, with a rectangular shape. It has four doors, four wheels, and a roof. The car can be driven, has windows that can be opened or closed, and has a steering wheel for controlling its movement.',[1121.5, 490.125]]]


# check the o/p obj id in this, scene ID = 575
example_obj_list2 = [] # get captions for scene ID = 1460

def get_query_prompt(objects):
	prompt = f'''You are an intelligent agent, tasked with generating Python code to move an autonomous robot around in an environment from natural language instructions.

	You are given a list of objects in the environment. Each object is characterized by an identifying number id, a name, a caption describing the object, xy coordinates of the center in image frame, in the following format: [id, 'name', 'caption',[x,y]]

	After the list of objects in the environment, you are given a natural language command asking the robot to navigate around the environment given from the visual perspective of an observer commanding the robot, and you are tasked with giving the most relevant object id. Use context clues from the environment to understand some of the commands. Use the center coordinates which are in image frame to figure out the closest object as a rule. The coordinate of the ego object is approximately (800,500). Use chain-of-thought reasoning, and explain your reasoning. Write out your reasoning and then give the final relevant object id. Here are two examples of the input and output formats:

	Example 1:

	Object List:
	{example_obj_list_dino_1}

	User Input:
	we need to park on the other side of the road behind that black car.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	1

	Example 2:

	{example_obj_list_dino_2}

	User Input:
	my store is just behind the white truck . park there please .

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	8

	Example 3:

	Object List:
	{example_obj_list_dino_3}

	User Input:
	parallel park in front of that black car on the left.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	0
    
	Respond ONLY in the following format. Make sure you think step by step, and write out your reasoning, then the code as shown below.

	Your Output:

	Reasoning: 
	[Thoroughly explain the reasoning behind your answer.]

	Object ID:
	# The relevant object ID.

	Given the following list of objects and the input language command, give me the object ID which should be the last line of your output:

	Object List:
	{objects}
	'''
	return prompt

def get_query_prompt_vlm_dino(objects):
	prompt = f'''You are an intelligent agent, tasked with visual grounding to move an autonomous robot around in an environment from natural language instructions.

	You are given a list of objects in the environment. Each object is characterized by an identifying number id, a name, a caption describing the object, xy coordinates of the center in image frame, in the following format: [id, 'name', 'caption',[x,y]]

	After the list of objects in the environment, you are given the whole image with object detection bounding boxes generated using grounding dino. After that, you are given a natural language command asking the robot to navigate around the environment given from the visual perspective of an observer commanding the robot, and you are tasked with giving the most relevant object id. Use context clues from the environment to understand some of the commands. Use the center coordinates which are in image frame to figure out the closest object as a rule. The coordinate of the ego object is approximately (800,500). Use chain-of-thought reasoning, and explain your reasoning. Write out your reasoning and then give the final relevant object id. Here are three examples of the input and output formats:

	Example 1:

	Object List:
	{example_obj_list_dino_1}

	Image with bounding boxes:
	<image>

	User Input:
	we need to park on the other side of the road behind that black car.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	1

	Example 2:

	{example_obj_list_dino_2}

	User Input:
	my store is just behind the white truck . park there please .

	Image with bounding boxes:
	<image>

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	8

	Example 3:

	Object List:
	{example_obj_list_dino_3}

	User Input:
	parallel park in front of that black car on the left.
	
	Image with bounding boxes:
	<image>

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	0
    
	Respond ONLY in the following format. Make sure you think step by step, and write out your reasoning, then the code as shown below.

	Your Output:

	Reasoning: 
	[Thoroughly explain the reasoning behind your answer.]

	Object ID:
	# The relevant object ID.

	Given the following list of objects, image with bounding boxes and the input language command, give me the object ID which should be the last line of your output:

	Object List:
	{objects}
	'''
	return prompt

def get_query_prompt_original(objects):
	prompt = f'''You are an intelligent agent, tasked with generating Python code to move an autonomous robot around in an environment from natural language instructions.

	You are given a list of objects in the environment. Each object is characterized by an identifying number id, a name, a caption describing the object, xyz coordinates of the center, in the following format: [id, 'name', 'caption',[x,y,z]]

	After the list of objects in the environment, you are given a natural language command asking the robot to navigate around the environment given from the visual perspective of an observer commanding the robot, and you are tasked with giving the most relevant object id. Use context clues from the environment to understand some of the commands. Use the center coordinates which are in cam2world frame to figure out the closest object as a rule. Use chain-of-thought reasoning, and explain your reasoning. Write out your reasoning and then give the final relevant object id. Here are two examples of the input and output formats:

	Example 1:

	Object List:
	{example_obj_list1}

	User Input:
	park in front of that white car on other side of the road.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	6

	Example 2:

	{example_object_list}

	User Input:
	Go near the chair which is facing forward.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	8

	Respond ONLY in the following format. Make sure you think step by step, and write out your reasoning, then the code as shown below.

	Your Output:

	Reasoning: 
	[Thoroughly explain the reasoning behind your answer.]

	Object ID:
	# The relevant object ID.

	Given the following list of objects and the input language command, give me the object ID which should be the last line of your output:

	Object List:
	{objects}
	'''
	return prompt

def get_query_prompt_vlm(objects):
	prompt = f'''You are an intelligent agent, tasked with generating Python code to move an autonomous robot around in an environment from natural language instructions.

	You are given a list of objects in the environment. Each object is characterized by an identifying number id, a name, a caption describing the object, xyz coordinates of the center, in the following format: [id, 'name', 'caption',[x,y,z]]

	After the list of objects in the environment, you are given a natural language command asking the robot to navigate around the environment given from the visual perspective of an observer commanding the robot, and you are tasked with giving the most relevant object id. Use context clues from the environment to understand some of the commands. Use the center coordinates which are in cam2world frame to figure out the closest object as a rule. Use chain-of-thought reasoning, and explain your reasoning. Write out your reasoning and then give the final relevant object id. Here are two examples of the input and output formats:

	Example 1:

	Object List:
	{example_obj_list1}

	User Input:
	park in front of that white car on other side of the road.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	6

	Example 2:

	{example_object_list}

	User Input:
	Go near the chair which is facing forward.

	Your Output:

	Reasoning:
	[Explain your reasoning here]

	Object ID:
	8

	Respond ONLY in the following format. Make sure you think step by step, and write out your reasoning, then the code as shown below.

	Your Output:

	Reasoning: 
	[Thoroughly explain the reasoning behind your answer.]

	Object ID:
	# The relevant object ID.

	Given the following list of objects and the input language command, give me the object ID which should be the last line of your output:

	Object List:
	{objects}
	'''
	return prompt
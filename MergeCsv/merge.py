import csv
data1 = []
data2 = []


with open('/home/rosageorge97/MajorProject/Results/result.csv', 'r') as file:
		reader = csv.reader(file)
		for row in reader:
			data1.append(row)
	
with open('/home/rosageorge97/MajorProject/Emotion-Analysis-in-Multimodal-data/lexical_features/ToneAnalyzer_transformed.csv', 'r') as file2:
		reader = csv.reader(file2)
		for row in reader:
			data2.append(row[1:])


data2 = data2[1:]

if len(data1) == len(data2)
	for ptr in range(len(data1)):
		data1[ptr] = data1[ptr] + data2[ptr]

	with open('/home/rosageorge97/MajorProject/Results/lexical_features_merged.csv', 'w', newline='') as file:
			writer = csv.writer(file)
			writer.writerows(data1)
else:
	print("Error: Length not equal")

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
	return temp

data2 = [1:]
if len(data1) == len(data2)
	for i in range(len(data1)):
		for j in range(len(data2)):
			data1[i].append(data2[i][j])



	with open('/home/rosageorge97/MajorProject/Results/lexical_features_merged.csv', 'w', newline='') as file:
			writer = csv.writer(file)
			writer.writerows(finalData)
else:
	print("Error: Length not equal")

import csv
data1 = []
data2 = []
def readCsv(fname):
	temp = []
	with open(fname, 'r') as file:
		reader = csv.reader(file)
		for row in reader:
			temp.append(row)
	return temp

readCsv('/home/rosageorge97/MajorProject/Results/result.csv')
readCsv('/home/rosageorge97/MajorProject/Emotion-Analysis-in-Multimodal-data/lexical_features/ToneAnalyzer_transformed.csv')

for i in data2 : 
    data1.append(i) 

with open('/home/rosageorge97/MajorProject/Results/lexical_features_merged.csv', 'w', newline='') as file:
		writer = csv.writer(file)
		writer.writerows(finalData)
		
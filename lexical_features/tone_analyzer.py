import json
import csv
from ibm_watson import ToneAnalyzerV3
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
data = []
unique_columns = ['Joy', 'Sadness', 'Tentative', 'Analytical', 'Fear', 'Anger']
finalData = []

authenticator = IAMAuthenticator('MBqZ6onRq7RiuewwUBz5CI9Ek1089WAR0CuHAWJ8-YPR')
tone_analyzer = ToneAnalyzerV3(
	version='2017-09-21',
	authenticator=authenticator
)
def readCsv(fname):

	with open(fname, 'r') as file:
		reader = csv.reader(file)
		for row in reader:
			data.append(row)

readCsv('transcripts.csv')
tone_analyzer.set_service_url('https://api.eu-gb.tone-analyzer.watson.cloud.ibm.com/instances/e65831e2-b356-4992-a87d-83525c0f901d')


for row in data:
	temp = []
	temp.append(row[0].upper())
	tone_analysis = tone_analyzer.tone(
		{'text': row[1]},
		content_type='application/json'
	).get_result()
	for i in tone_analysis['document_tone']['tones']:
		temp.append(i['tone_name'])
		temp.append(i['score'])
	finalData.append(temp)


with open('ToneAnalyzer.csv', 'w', newline='') as file:
		writer = csv.writer(file)
		writer.writerows(finalData)
		
	# print(json.dumps(tone_analysis, indent=2)) #tones[0].tone_name +     ", Score: " + body.document_tone.tones[0].score);



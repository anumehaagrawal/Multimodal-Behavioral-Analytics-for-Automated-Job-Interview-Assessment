import wave
import contextlib
import csv
fname = 'P3.wav'

data = []
finalData = []
def calculateDuration(fname):
	with contextlib.closing(wave.open(fname,'r')) as f:
		frames = f.getnframes()
		rate = f.getframerate()
		duration = frames / float(rate)
		return duration

def readCsv(fname):

	with open(fname, 'r') as file:
		reader = csv.reader(file)
		for row in reader:
			temp = row
			temp[0] = temp[0].upper()
			temp[1] =  " ".join(temp[1].replace('Interviewer:','').replace('Interviewee:','').replace('Interviewer:','').replace('.','').replace('|','').split())

			data.append(temp)

def counts(id,text):
	
	duration = calculateDuration(id+'.wav')
	words = text.split()
	unique_words = set(text.split(' '))
	countWords = len(words)
	uniqueCountWords = len(unique_words)
	wps = countWords/duration
	uwps = uniqueCountWords/duration
	noFillers = text.replace('like','').replace('uhh','').replace('um','').replace('umm','').replace('Umm','').replace('Mmm-hmm','').replace('hmm','').replace('Ahh','')
	countWithoutFillers = countWords

	finalData.append([id, countWords, uniqueCountWords, wps, uwps, countWithoutFillers])

def main():     
	readCsv('p3.csv')
	for i in data:
		counts(i[0],i[1])
	print(finalData)
if __name__ == '__main__':
	main()
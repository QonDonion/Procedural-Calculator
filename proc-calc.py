#made by QonDonion (qawa)!!!
import re, sys, time
sys.setrecursionlimit(100)

simplests = []
regexComplexes = []
rawDefinitions = []

def convertToFINDregex(ex, replace): # replace: { 'x': '!!!' }
    ex = escapeSpecialChars(ex)
    for i in replace: ex = ex.replace(i, replace[i])
    return ex
def convertToEXTRACTregex(ex, var, replace):
    ex = escapeSpecialChars(ex)
    where = ex.find(var)
    regex = f"(?<={ex[:where]}){replace[var]}(?={ex[where+1:]})"
    for i in replace: regex = regex.replace(i, replace[i])
    return regex
def escapeSpecialChars(string):
	specialchars = re.finditer("\\.|\\+|\\*|\\?|\\^|\\$|\\(|\\)|\\[|\\]|\\{|\\}|\\||\\\\", string)
	offset = 0
	for i in specialchars: string = string[:(i.start())+offset]+"\\"+string[(i.end()-1)+offset:]; offset += 1
	return string
	
def SOLVE(ex, history=[], usedDefs=[], branch=()):
    answers = []
    for i in regexComplexes:
    	match = re.finditer(i[0], ex)
    	for x, j in enumerate(match):
    		for y, k in enumerate(i[1].value({'ex' : j.group()})):
    		    print(i[0], ex, "step:", len(history), rawDefinitions[i[2]])
    		    replaced = ex[:j.start()]+k+ex[j.end():]
    		    h = history.copy(); h.append(replaced)
    		    u = usedDefs.copy(); u.append(i[2])
    		    if replaced in simplests:
    		    		#solution = history+[replaced]
    		    		answers.append([len(h), h, u])
    		    elif replaced not in history:
    		    	ans = SOLVE(replaced, h, u)
    		    	if ans: answers+=ans
    return answers
def makeSIMPLEregexComplex(ex, ruleIndex=0):
	# Ox Ow Ou Ov Om Oy Oj Ot invented here, Ox originated from ⊗
	pattern = escapeSpecialChars(ex).split("=")
	equal = ex.split("=")
	def Ow(Ox):
		Ov = equal.copy()
		Ov.remove(Ox['ex'])
		return Ov
	Ou = lambda:0
	Ou.value = Ow
	return [ [i, Ou, ruleIndex] for i in pattern ]
def makeCOMPLEXregexComplex():
	def Ow():
		pass
	return Ow
def convertToRegexComplexes(string):
	global regexComplexes, rawDefinitions
	rawDefinitions = exes = string.split("\n")
	for index, i in enumerate(exes):
		regexComplexes += makeSIMPLEregexComplex(i, index)
		simplests.append(i.split("=")[0])
		
def showSolution(ex):
	print(ex+":")
	bestSolution = min(SOLVE(ex))
	for i, j in zip(bestSolution[1], bestSolution[2]):
		print(f" = {i}  [ {rawDefinitions[j]} ]")
	

class simplify():
	def __init__(self, ex, Ox=[], Ow=[]):
		self.branches = []
		self.ex = ex
		self.history = Ox if Ox else [ex]
		self.usedDefinitions = Ow
		
	def next(self):
		for i in self.branches:
			if ans:=i.next(): return ans
		if not self.branches:
			return self.solve()
			
	def get_answer(self):
			while 1:
				if ans:=self.next(): return ans
			
	def solve(self):
		#print(self.ex)
		for i in regexComplexes:
			match = re.finditer(i[0], self.ex)
			for x, j in enumerate(match):
				for y, k in enumerate(i[1].value({'ex' : j.group()})):
					replaced = self.ex[:j.start()]+k+self.ex[j.end():]
					h = self.history.copy(); h.append(replaced)
					u = self.usedDefinitions.copy(); u.append(i[2])
					if replaced in simplests:
						return replaced
					elif replaced not in self.history:
						self.branches.append(simplify(replaced, h, u))
				
# TESTING AREA #
#print(convertToEXTRACTregex("aa roxt 567", "x", {'x' : "[^\\|]*?", 'y' : "[0-9]"}))
#print(convertToFINDregex("+xy|+wz|", {'x' : "[^\\|]*?", 'y' : "[0-9]"}))
#print(convertToEXTRACTregex("+xy|+wz|", "x", {'x' : "[^\\|]*?", 'y' : "[0-9]"}))
#print(makeSIMPLEregexComplex("+0|=-0|=+|=-|=+1|-1|"))

"""def x():
	l = [0, 1, 2, 3, 4, 5, 6]
	def y():
		return l.copy().pop()
	return y
z = x()
for i in range(6): # should not count down
	print(z())"""

convertToRegexComplexes(
"""+0|=-0|=+|=-|=+1|-1|
+1|=+1|+0|
+2|=+1|+1|
+3|=+2|+1|
+4|=+3|+1|
+5|=+4|+1|
+6|=+5|+1|
+7|=+6|+1|
+8|=+7|+1|
+9|=+8|+1|
+10|=+9|+1|"""
)

#print( SOLVE(
#"+1|+2|+1|"
#) )
#showSolution("+2|+2|")

X = simplify("+3|+4|")
#for i in range(4)
#	X.next()
#	print("...")
#	time.sleep(1)
print(X.ex)
print("ANSWER!!:", X.get_answer())

import array as arr 

arraynum=arr.array('i',[3,1,3,5,7,9,3])
print("og array: ",str(arraynum))
print("number of occurences of no 3: ",arraynum.count(3))
arraynum.reverse()
print("reversed: ", str(arraynum))
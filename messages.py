import sys

raw_dict, raw_msgs, _ = sys.stdin.read().split('#')

dictionary = raw_dict.strip().splitlines()
messages = raw_msgs.strip().splitlines()



print("Dictionary:", dictionary)
print("Messages:", messages)


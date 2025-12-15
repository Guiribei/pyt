import sys

def is_even(number : int) -> str:
	if number % 2 == 0:
		return "I'm Even."
	return "I'm Odd."

def main():
	try:
		if len(sys.argv) > 2:
			raise AssertionError("more than one argument is provided")
		elif len(sys.argv) == 1:
			sys.exit()
		try:
			number = int(sys.argv[1])
			print(is_even(number))
		except:
			raise AssertionError("argument is not an integer")
	except Exception as ex:
		print(f"AssertionError: {ex}")


if __name__ == "__main__":
	main()
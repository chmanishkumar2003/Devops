def home():
	return "Welcome to Devops ci/cd Project"

def health_check():
	return{
		"status":"healthy",
		"application": "Devops Practise App",
		"version" : "1.0"
	      }
if __name__ == "__main__":
	print(home())
	print(health_check())

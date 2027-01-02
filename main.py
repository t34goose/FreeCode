from wsgiref.simple_server import make_server
import sys
from parser import parsefle


if sys.argv[1:] == []:
	port = 8000
else:
	port = int(sys.argv[1])

def getpage(filename, path):
	try:
		html = parsefle("html/" + filename)
		status = "200 OK"
	except (IsADirectoryError, FileNotFoundError):
		status = "404 Not Found"
		try:
			html = parsefle("html/errors.xml").replace("{errNo}", "404").replace("{errMessage}",f"The page you're looking for, {filename.split(".",1)[0]}, doesn't exist.")
		except:
			html = f"404: File {filename} not found."
	return html, status

def getcss(filename):
	try:
		with open(f"html/{filename}") as f:
			css = f.read()
		status = "200 OK"
	except (IsADirectoryError, FileNotFoundError):
		css = f"404: File {filename} not found."
		status = "404 Not Found"
	return css, status

def getico(filename):
	try:
		with open(f"html/{filename}","rb") as f:
			ico = f.read()
		status = "200 OK"
	except (IsADirectoryError, FileNotFoundError):
		ico = b""
		status = "404 Not Found"
	return ico, status


def homepage():
	page, status = getpage("index.xml", [])
	return page.replace("{titlesign}", "Home"), status

def course(path):
	if len(path) == 1:
		name = "course"
		tSign = "Course List"
	else:
		name = path[-1].replace(".html","")
		tSign = name.capitalize()
	page, status = getpage(f"{name}.xml", [])
	return (page.replace("{titlesign}",tSign), status)

def server(environ, start_response):
	path_info = environ['PATH_INFO']
	path = path_info.split("/")
	request_method = environ['REQUEST_METHOD']
	while "" in path:
		path.remove("")

	CT = "text/html"

	if request_method not in ["GET"]:
		try:
			response_body = getpage("errors.xml",[])[0].replace("{errNo}", "404").replace("{errMessage}",f"The method {request_method} is not allowed.")
		except:
			response_body = f"405: Method {request_method} not allowed"
		status = "405 Method Not Allowed"

	if request_method == "GET":
		if path == [] or path[0] == "home":
			response_body, status = homepage()
			response_body = response_body.encode("utf-8")
		elif path[0] == "course":
			response_body, status = course(path)
			response_body = response_body.encode("utf-8")
		elif path[0] in ["login", "register"]:
			page, status = getpage(f"{path[0]}.xml", [])
			response_body = page.replace("{titlesign}", "Login").encode("utf-8")
		elif path[-1].endswith(".css"):
			response_body, status = getcss(path[-1])
			response_body = response_body.encode("utf-8")
			if status == "200 OK":
				CT = "text/css"
		elif path[-1].endswith(".svg"):
			response_body, status = getcss(path[-1])
			response_body = response_body.encode("utf-8")
			if status == "200 OK":
				CT = "image/svg+xml"
		elif path[-1].endswith(".js"):
			response_body, status = getcss(path[-1])
			response_body = response_body.encode("utf-8")
			if status == "200 OK":
				CT = "text/javascript"
		elif path[-1].endswith(".ico"):
			response_body, status = getico(path[-1])
			if status == "200 OK":
				CT = "image/x-icon"
		else:
			response_body = getpage("errors.xml",[])[0].replace("{errNo}", "404").replace("{errMessage}",f"The page you're looking for, {path[-1]}, doesn't exist.").encode("utf-8")
			status = "404 Not Found"

	headers = [('Content-type', CT)]
	start_response(status, headers)
	return [response_body]

print("Starting server...")
httpd = make_server('', port, server)
print(f"Serving on port {port}...")
httpd.serve_forever()

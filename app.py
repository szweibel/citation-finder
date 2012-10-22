# import requests
import os
from flask import Flask, request, render_template, jsonify
from crossref import fetch_links

# create application
app = Flask(__name__)

@app.route('/fetch-cite', methods=['POST'])
def fetch_cite():
    if request.method == 'POST':
        cite = request.form.items()[0][0]
        results = fetch_links(cite)
        return jsonify(results)


@app.route('/resolve')
def fetch_sfx():
	url = 'http://sfx.cuny.edu:9003/sfx_local'
	# test = requests.get(url, params=citation)
	return jsonify({'url' : url + '?' + 'year=' + request.args.get('year') + '&' +
		'id=doi:' + request.args.get('doi') + '&' + 'atitle=' + request.args.get('atitle').replace (" ", "+")})

@app.route('/', methods=['GET','POST'])
def home():
	return render_template('index.html')




if __name__ == '__main__':
    # Bind to PORT if defined, otherwise default to 5000.
    port = int(os.environ.get('PORT', 5000))
    app.debug = True
    app.run(host='0.0.0.0', port=port)
    # app.run()
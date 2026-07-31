
# Goal:

Create a web tool that detects kanji (hieroglyphics) and shows the correct reading, dictionary form and part of speech. Also uses a translation model

# Knowledge and tools:

Non-english text processing with specialized libraries, non-space based tokenization, translation model usage, web app development, logging

# Plan

1. Define precise goals
2. Select existing tools
3. design the nlp pipeline
	1. Kanji to kana
		1. Receive japanese sentence
		2. Tokenize
		3. Using two approaches: coded with a classic nlp library and received as output from a language model using prompt engineering
			1. Determine pronunciation for each token
			2. Get part of speech for each token
			3. Detect unknown words
		4. produce formatted output
4. Design the web app
	1. frontend
		1. input
		2. output
		3. highlighting and formatting
		4. copy button
	2. backend
		1. processing requests
		2. running nlp pipeline
		3. returning results
		4. logging errors
			1. finding bugs during development
			2. monitoring how the app behaves in production
			3. improving the nlp pipeline

# Execution

## 1. Defining goals

1. Create a web app for generating furigana for kanji, translation and analysis
2. Functionality - user input: japanese text with kanji, output - text with furigana added and highlighted, optional translation, further analysis with part of speech tagging,
## 2. Selecting tools

SudachiPy (for tokenization, part of speech tagging, unknown word handling), react (frontend), fastapi (backend), built-in logging library, hugging face Mitsua/elan-mt-bt-ja-en model for translation

## 3. Project structure

nlp/ - processing, analysis and translation
web/
	front/ - frontend
	back/ - backend
logging - logging (wow)

## 4. NLP Pipeline

1. Check if the input text contains any japanese at all
2. Tokenize with SudachiPy
3. Get readings of kanji
4. get parts of speech
5. Translate to english using the hugging face model

## 5. Logging

## Logging user requests

Understanding log levels:
- DEBUG
	- Useful while developing, very detailed info - token list, readings, dictionary ids
- INFO
	- normal application events
	- On submit log:
		- Request received
		- Processing completed
		- text length
		- number of tokens
		- dictionary version
		- number of unknown words
		- processing time
		- success or fail
- WARNING
	- something weird happened but the app recovered
- ERROR
	- the request failed

Overall:
- **DEBUG:** Detailed NLP pipeline information (development only).
- **INFO:** Request lifecycle, input details, processing time, and success/failure.
- **WARNING:** Recoverable issues such as unknown words or ambiguous conversions.
- **ERROR:** Exceptions with stack traces and enough context to diagnose the problem.

Log structure: better to use something like json over free-form sentences
```
{
'level': 'INFO' 
'duration_ms': '42' 
'tokens': '17' 
'status': 'success'
}
```
## 6. Designing the web app

1. Using react for frontend
		fully vibecoded, I aint spending my time on this
2. Using fastapi for backend
		super simple, only one endpoint, used pydantic for request validation

# Results

Neat simple web app, works pretty fast, decently good quality of translation and analysis.

# NOT DONE

Logging and testing are super oversimplified, there is some of that present, but definitely not prod level


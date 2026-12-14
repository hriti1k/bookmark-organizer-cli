# Bookmark Organizer CLI

Store HTTP(S) bookmarks in a local JSON file, search titles/tags and prevent duplicate URLs. No network requests.

## Requirements
Python 3.10+. No paid services or credentials required.

## Run
```sh
python app.py --add "Java notes" https://example.com study
python app.py --search study
```

## Verify
```sh
python -m unittest -v
```

## Learning and limitations
This is an AI-assisted educational mini-project, not a production service. Review the source, run the examples, and extend it yourself. Sample data is synthetic. Do not upload real personal information or credentials.

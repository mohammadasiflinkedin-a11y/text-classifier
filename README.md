# News topic classifier

Classifies newsgroup posts into 4 topics (space, medicine, cars, computer graphics) using TF-IDF features and logistic regression (scikit-learn).

## Method
- Data: 20 Newsgroups, 4 categories, with headers, footers and quoted replies removed so the model can't use easy clues
- Features: TF-IDF on words (English stop words removed)
- Model: logistic regression, compared with a baseline that always predicts the most common class

## Results
- Baseline accuracy: 25.1% (always guessing the most common class)
- Model accuracy: 86.5% on 1,575 test posts (212 mistakes)
- Easiest topic: rec.autos (367 of 396 posts correct, 92.7%). Hardest topic: sci.space (319 of 394 correct, 81.0%)
- Two of the largest confusions: 40 sci.med posts and 40 sci.space posts were predicted as rec.autos
- The strongest words the model learned look sensible, for example nasa, orbit and moon for space; doctor, disease and treatment for medicine; car, engine and ford for cars

## Error analysis
Cars act as a catch-all class: medical and space posts that talk about buying, using or fixing things get pulled toward it. Some errors are posts with almost no topic words, for example a mailing-list complaint posted in the graphics group. This explanation is a guess I haven't tested; checking it would mean reading many more of the misclassified posts.

## Limitations
- Only 4 topics, and 1990s Usenet text, so it may not work on modern writing
- One train/test split and no hyperparameter tuning
- Bag-of-words ignores word order and meaning

## Run it yourself
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python classify.py
```
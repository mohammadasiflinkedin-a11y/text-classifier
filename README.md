# News topic classifier

Classifies newsgroup posts into 4 topics (space, medicine, cars, computer graphics) using TF-IDF features and logistic regression (scikit-learn).

## Method
- Data: 20 Newsgroups, 4 categories, with headers, footers and quoted replies removed so the model can't use easy clues
- Features: TF-IDF on words (English stop words removed)
- Model: logistic regression, compared with a baseline that always predicts the most common class

## Results
- Baseline accuracy: FILL IN
- Model accuracy: FILL IN
- Easiest class: FILL IN (F1 FILL IN). Hardest class: FILL IN (F1 FILL IN)
- Most confused pair: FILL IN and FILL IN

## Error analysis
The model made FILL IN mistakes out of FILL IN test posts. Looking at the errors, many posts are very short or off-topic (for example, a mailing-list complaint posted in the graphics group), so they contain almost no topic words. FILL IN one more observation in your own words.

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
The biggest confusion was posts from the medical and space groups being predicted as cars (about 40 each), so the cars class acts as a catch-all for casual posts about buying or using things. Cars were the easiest topic and space was the hardest. This is a guess I haven't tested; checking it would mean reading more of the misclassified posts.

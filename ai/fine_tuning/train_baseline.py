"""Baseline document classifier evaluation. Uses sklearn TF-IDF + logistic regression if
available, otherwise a Naive Bayes classifier implemented here. Real metrics, synthetic data."""
import json, math, os, re
from collections import Counter, defaultdict
from prepare_dataset import prepare


class NaiveBayes:
    def fit(self, texts, labels):
        self.labels = sorted(set(labels))
        self.prior = {l: math.log(labels.count(l) / len(labels)) for l in self.labels}
        self.counts = {l: Counter() for l in self.labels}
        self.totals = Counter()
        vocab = set()
        for text, label in zip(texts, labels):
            for tok in re.findall(r"[a-z]+", text.lower()):
                self.counts[label][tok] += 1
                self.totals[label] += 1
                vocab.add(tok)
        self.vocab = vocab
        return self

    def predict(self, texts):
        out = []
        for text in texts:
            toks = re.findall(r"[a-z]+", text.lower())
            best, best_score = None, -1e18
            for label in self.labels:
                score = self.prior[label]
                denom = self.totals[label] + len(self.vocab)
                for tok in toks:
                    score += math.log((self.counts[label][tok] + 1) / denom)
                if score > best_score:
                    best, best_score = label, score
            out.append(best)
        return out


def evaluate():
    data = prepare()
    train, test = data["train"], data["test"]
    x_train = [r["text"] for r in train]; y_train = [r["label"] for r in train]
    x_test = [r["text"] for r in test]; y_test = [r["label"] for r in test]
    engine = "naive_bayes_local"
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression
        vec = TfidfVectorizer()
        clf = LogisticRegression(max_iter=1000).fit(vec.fit_transform(x_train), y_train)
        pred = list(clf.predict(vec.transform(x_test)))
        engine = "tfidf_logreg_sklearn"
    except ImportError:
        pred = NaiveBayes().fit(x_train, y_train).predict(x_test)
    correct = sum(1 for a, b in zip(pred, y_test) if a == b)
    per_label = {}
    for label in sorted(set(y_test)):
        idx = [i for i, y in enumerate(y_test) if y == label]
        per_label[label] = round(sum(1 for i in idx if pred[i] == label) / max(1, len(idx)), 4)
    result = {"engine": engine, "synthetic_data": True, "train_size": len(train), "test_size": len(test),
              "accuracy": round(correct / max(1, len(y_test)), 4), "per_label_accuracy": per_label,
              "dataset_stats": data["stats"]}
    out_path = os.path.join(os.path.dirname(__file__), "baseline_results.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    return result


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2))

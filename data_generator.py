import nlpaug.augmenter.word as naw

# This uses WordNet (very light) instead of a heavy AI model
aug = naw.SynonymAug(aug_src='wordnet')
text = "Consider the sum"
print(aug.augment(text))
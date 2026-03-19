from transformers import DistilBertTokenizer, DistilBertModel
import torch

tokenizer = DistilBertTokenizer.from_pretrained("distilbert-base-uncased")
model = DistilBertModel.from_pretrained("distilbert-base-uncased")

def get_embeddings(text_list):
    inputs = tokenizer(text_list, padding=True, truncation=True, return_tensors="pt")
    outputs = model(**inputs)
    return outputs.last_hidden_state[:,0,:].detach().numpy()

# Replace TF-IDF with:
X_text_train = get_embeddings(train["journal_text"].tolist())
X_text_test = get_embeddings(test["journal_text"].tolist())
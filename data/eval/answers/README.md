# Answers by question

[Question index](../README.md) · [Human answers CSV](gold_answers_200.csv) · [Generated answers CSV](generated_answers_1200.csv)

Each question has one to three human annotations. Repeated or conflicting answers are retained. The tables show six saved model answers per question. Budgets count evidence tokens. Use Ctrl+F or Cmd+F to find a question number.

## Q001

**What are the three regularization terms?**

[Robustly Leveraging Prior Knowledge in Text Classification](https://arxiv.org/pdf/1503.00841) · [arXiv](https://arxiv.org/abs/1503.00841)

- **Human reference 1** — a regularization term associated with neutral features, the maximum entropy of class distribution regularization term, the KL divergence between reference and predicted class distribution
- **Human reference 2** — a regularization term associated with neutral features, the maximum entropy of class distribution, KL divergence between reference and predicted class distribution

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | (1) A regularization term associated with neutral features; (2) maximum entropy of the class distribution; and (3) KL divergence between the reference and predicted class distributions. | 1. Neutral-feature regularization: add KL divergence from a uniform class preference distribution for neutral features, \\(\\mathcal{O}\_{NE}\\). 2. Maximum-entropy regularization: constrain the predicted class distribution on unlabeled data toward maximum entropy, \\(\\mathcal{O}\_{ME}\\). 3. Class-distribution KL regularization: add KL divergence between a reference/preference class distribution and the predicted class distribution, \\(\\mathcal{O}\_{KL}\\). |
| 2000 | 1. A regularization term associated with neutral features. 2. A maximum-entropy regularization term on the class distribution. 3. KL divergence between the reference and predicted class distributions. | 1. A neutral-feature regularization term using a uniform class distribution for neutral features. 2. A maximum-entropy regularization term on the predicted class distribution. 3. A KL-divergence regularization term between a reference class distribution and the predicted class distribution. |
| 4000 | 1. A regularization term associated with neutral features. 2. A maximum-entropy regularization term on the class distribution. 3. A KL-divergence regularization term between the reference and predicted class distributions. | 1. A neutral-feature regularization term that forces neutral features toward a uniform class distribution. 2. A maximum-entropy regularization term on the predicted class distribution. 3. A KL-divergence regularization term between a reference class distribution and the predicted class distribution. |

## Q002

**Do they report results only on English data?**

[Argumentation Mining in User-Generated Web Discourse](https://arxiv.org/pdf/1601.02403) · [arXiv](https://arxiv.org/abs/1601.02403)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | No | Unanswerable |
| 2000 | No | Unanswerable |
| 4000 | No | Unanswerable |

## Q003

**What does an individual model consist of?**

[A Bayesian Model of Multilingual Unsupervised Semantic Role Induction](https://arxiv.org/pdf/1603.01514) · [arXiv](https://arxiv.org/abs/1603.01514)

- **Human reference 1** — Bayesian model of garg2012unsupervised as our base monolingual model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Copies of the monolingual model for each language, coupled by additional crosslingual latent variables that capture crosslingual semantic role patterns. | An individual model consists of a monolingual model for each language plus crosslingual latent variables that couple corresponding aligned argument-role variables across languages. |
| 2000 | An individual model for each language, plus crosslingual latent variables that capture role alignments across languages. | An individual model consists of a monolingual model for each language. |
| 4000 | Individual monolingual models for each language plus additional latent variables that capture alignments between roles across languages. | An individual model for each language is a Bayesian monolingual semantic role induction model; crosslingual latent variables are added separately to capture soft role agreement between aligned constituents. |

## Q004

**What manual Pyramid scores are used?**

[Revisiting Summarization Evaluation for Scientific Articles](https://arxiv.org/pdf/1604.00400) · [arXiv](https://arxiv.org/abs/1604.00400)

- **Human reference 1** — higher tiers of the pyramid
- **Human reference 2** — following the pyramid framework, we design an annotation scheme

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Semi-manual human Pyramid evaluation scores from the TAC 2014 scientific summarization dataset. | Unanswerable |
| 2000 | Semi-manual human Pyramid evaluation scores from the TAC 2014 scientific summarization dataset. | Semi-manual Pyramid scores based on annotated content-unit “nuggets” extracted from gold human-written summaries, weighted by their occurrence tiers across the human summaries. |
| 4000 | Semi-manual human Pyramid evaluation scores. | Semi-manual Pyramid evaluation scores based on annotated content-unit “nuggets” in the gold human summaries, weighted by their frequency tiers across those summaries. |

## Q005

**Do the authors also try the model on other datasets?**

[Character-Level Question Answering with Attention](https://arxiv.org/pdf/1604.00727) · [arXiv](https://arxiv.org/abs/1604.00727)

- **Human reference 1** — No
- **Human reference 2** — No

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | No | Unanswerable |
| 4000 | No | Unanswerable |

## Q006

**Did they only experiment with one language pair?**

[To Swap or Not to Swap? Exploiting Dependency Word Pairs for Reordering in Statistical Machine Translation](https://arxiv.org/pdf/1608.01084) · [arXiv](https://arxiv.org/abs/1608.01084)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | No |
| 2000 | Yes | Yes |
| 4000 | Yes | Yes |

## Q007

**what standard dataset were used?**

[Robust Named Entity Recognition in Idiosyncratic Domains](https://arxiv.org/pdf/1608.06757) · [arXiv](https://arxiv.org/abs/1608.06757)

- **Human reference 1** — The GENIA Corpus , CoNLL2003
- **Human reference 2** — GENIA Corpus BIBREF3, CoNLL2003 BIBREF14, KORE50 BIBREF21 , ACE2004 BIBREF22 and MSNBC
- **Human reference 3** — CoNLL2003-testA, GENIA

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | GENIA Corpus and CoNLL2003. | GENIA Corpus and CoNLL2003. |
| 2000 | GENIA Corpus and CoNLL2003. | GENIA Corpus and CoNLL2003. |
| 4000 | CoNLL2003 (Reuters RCV-1 news corpus) and the GENIA Corpus (biomedical PubMed/Medline abstracts). | GENIA Corpus and CoNLL2003. |

## Q008

**What is the model architecture used?**

[Visual Question: Predicting If a Crowd Will Agree on the Answer](https://arxiv.org/pdf/1608.08188) · [arXiv](https://arxiv.org/abs/1608.08188)

- **Human reference 1** — LSTM to encode the question, VGG16 to extract visual features. The outputs of LSTM and VGG16 are multiplied element-wise and sent to a softmax layer.
- **Human reference 2** — random forest, The question is encoded with a 1024-dimensional LSTM model that takes in a one-hot descriptor of each word in the question. The image is described with the 4096-dimensional output from the last fully connected layer of the Convolutional Neural Network (CNN), VGG16 BIBREF25 . The system performs an element-wise multiplication of the image and question features, after linearly transforming the image descriptor to 1024 dimensions. The final layer of the architecture is a softmax layer.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A 1024-dimensional LSTM encodes one-hot question words; VGG16 provides a 4096-dimensional image feature, linearly transformed to 1024 dimensions and combined with the question feature by element-wise multiplication, followed by a softmax layer. | Two models are used: - A random forest with 25 decision trees, using 2,497 features: 5 salient-object probabilities plus 2,492 question features. - A VQA-style deep model: a 1024-dimensional LSTM encodes the question; VGG16 provides a 4096-dimensional image feature, linearly transformed to 1024 dimensions; image and question features are combined by element-wise multiplication and passed to a softmax output layer. |
| 2000 | A 1024-dimensional LSTM encodes one-hot question words; VGG16 provides 4096-dimensional image features, linearly transformed to 1024 dimensions and combined with question features by element-wise multiplication; a final softmax layer predicts agreement/disagreement. A random-forest alternative uses 25 trees with default Matlab parameters. | A random forest with 25 trees using 2,497 handcrafted image and question features, and an adapted VQA deep model with a 1024-dimensional LSTM question encoder, 4096-dimensional VGG16 image features linearly projected to 1024 dimensions, element-wise image-question feature multiplication, and a softmax output layer. |
| 4000 | A random forest classifier with 25 decision trees using 2,497 features: five salient-object-subitizing image features and 2,492 question features. A deep-learning alternative uses a 1024-dimensional LSTM question encoding, VGG16 4096-dimensional image features linearly transformed to 1024 dimensions, element-wise image–question multiplication, and a softmax output layer. | Two models are used: - Random forest: 25 decision trees using 2,497 features—five salient-object probabilities plus question length and one-hot encodings of the first two question words. - Deep learning LSTM-CNN: a 1024-dimensional LSTM question encoder and 4096-dimensional VGG16 image feature, with the image linearly projected to 1024 dimensions; image and question features are combined by element-wise multiplication and classified with a softmax layer. |

## Q009

**What predictive model do they build?**

[Identifying Dogmatism in Social Media: Signals and Models](https://arxiv.org/pdf/1609.00425) · [arXiv](https://arxiv.org/abs/1609.00425)

- **Human reference 1** — logistic regression models
- **Human reference 2** — logistic regression models based on unigram bag-of-words features (BOW), sentiment signals (SENT), the linguistic features from our earlier analyses (LING), and combinations of these features.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A statistical model that classifies dogmatic Reddit posts/comments using linguistic and behavioral features. | A logistic regression classifier that predicts dogmatic versus non-dogmatic comments using unigram bag-of-words, sentiment, and linguistically motivated features. |
| 2000 | A statistical classifier that predicts dogmatic versus non-dogmatic Reddit comments using linguistic features. | They build logistic-regression classifiers to distinguish dogmatic from non-dogmatic comments, using TF-IDF unigram bag-of-words, sentiment signals, and theory-driven linguistic features, alone and in combination. |
| 4000 | A logistic-regression classifier that predicts dogmatic versus non-dogmatic Reddit comments, using TF-IDF unigram bag-of-words and theory-driven linguistic features. | A classifier that predicts whether Reddit comments are dogmatic or non-dogmatic, using logistic regression with unigram bag-of-words, sentiment, and linguistically motivated features. |

## Q010

**What embedding techniques are explored in the paper?**

[Improving Correlation with Human Judgments by Integrating Semantic Similarity with Second--Order Vectors](https://arxiv.org/pdf/1609.00559) · [arXiv](https://arxiv.org/abs/1609.00559)

- **Human reference 1** — Skip–gram, CBOW
- **Human reference 2** — integrated vector-res, vector-faith, Skip–gram, CBOW

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Continuous bag-of-words (CBOW) and Skip-gram word embeddings are discussed, along with integrating semantic similarity into word embeddings trained on pairwise semantic-similarity values and co-occurrence statistics. | word2vec and various other word embedding methods evaluated on the same reference standards. |
| 2000 | Second-order co-occurrence vectors integrating taxonomy-derived semantic similarity scores; word embeddings using CBOW and Skip-gram approaches; and a retrofitting vector method incorporating ontological information. | Word, phrase, and sentence embeddings learned from structured corpora such as literature and dictionary entries; the paper also compares its method with various word embedding approaches. |
| 4000 | Word embeddings, including continuous bag of words (CBOW) and Skip-gram; embeddings learned from structured corpora such as literature and dictionary entries. | Word, phrase, and sentence embeddings learned from structured corpora such as biomedical literature and dictionary entries; various word embedding methods are also compared with the proposed approach. |

## Q011

**How do they show there is space for further improvement?**

[Embracing data abundance: BookTest Dataset for Reading Comprehension](https://arxiv.org/pdf/1610.00956) · [arXiv](https://arxiv.org/abs/1610.00956)

- **Human reference 1** — by testing humans on a random subset of 50 named entity and 50 common noun validation questions that the psr ensemble could not answer correctly
- **Human reference 2** — majority of questions that our system could not answer so far are in fact answerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They conducted their own human study, showing human performance still exceeded their model on the Children’s Book Test. | They tested 10 non-native English speakers on 50 named-entity and 50 common-noun CBT validation questions that their ensemble answered incorrectly. A majority of these questions were answerable by humans, indicating remaining room for improvement. |
| 2000 | By testing 10 non-native English speakers on 100 CBT validation questions that their ensemble answered incorrectly. A majority were answerable by humans; an oracle combining correct ensemble or human answers would exceed 92% accuracy on named-entity datasets and 96% on common-noun datasets. | They tested 10 non-native English speakers on 50 named-entity and 50 common-noun CBT validation questions that their ensemble answered incorrectly. A majority of these questions were answerable by humans, indicating remaining room for improvement. |
| 4000 | They tested 10 humans on 100 CBT validation questions that their ensemble answered incorrectly. A majority of these questions were answerable by humans, suggesting the original human baselines may be underestimated and that performance can still improve. | They tested 10 non-native English speakers on 50 named-entity and 50 common-noun CBT validation questions that the psr ensemble answered incorrectly. A majority of these questions were answered correctly by humans, indicating remaining room for improvement. |

## Q012

**What are the state of the art models?**

[A Deeper Look into Sarcastic Tweets Using Deep Convolutional Neural Networks](https://arxiv.org/pdf/1610.08815) · [arXiv](https://arxiv.org/abs/1610.08815)

- **Human reference 1** — BIBREF9 , BIBREF8
- **Human reference 2** — BIBREF9 , BIBREF8

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | The methods by BIBREF9 and BIBREF8. |
| 2000 | Unanswerable | The state-of-the-art approaches are the methods by BIBREF9 and BIBREF8. |
| 4000 | BIBREF9 and BIBREF8. | BIBREF9’s implicit/explicit incongruity-based method and BIBREF8’s language-independent feature-based method using n-grams, word-shape patterns, pointedness, and punctuation features. |

## Q013

**What pooling function is used?**

[Quasi-Recurrent Neural Networks](https://arxiv.org/pdf/1611.01576) · [arXiv](https://arxiv.org/abs/1611.01576)

- **Human reference 1** — dynamic average pooling
- **Human reference 2** — f-pooling, fo-pooling, and ifo-pooling

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | f-pooling, fo-pooling, and ifo-pooling are described; the experimental passage does not specify which was used. | The pooling function keeps the previous pooling state for a stochastic subset of channels, equivalent to stochastically setting forget-gate channels to 1 (zoneout). |
| 2000 | f-pooling, fo-pooling, and ifo-pooling are described; the simplest, dynamic average pooling, uses only a forget gate. | Unanswerable |
| 4000 | f-pooling, fo-pooling, and ifo-pooling. | f-pooling, fo-pooling, and ifo-pooling are described as pooling-function options; the language model used a gated QRNN, and zoneout was applied to its forget gates. |

## Q014

**Which Facebook pages did they look at?**

[Distant supervision for emotion detection using Facebook reactions](https://arxiv.org/pdf/1611.02988) · [arXiv](https://arxiv.org/abs/1611.02988)

- **Human reference 1** — FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, Disney
- **Human reference 2** — FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, Disney.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | News, cooking, and TV-show Facebook pages. | FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, and Disney. |
| 2000 | FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, and Disney. | FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, and Disney. |
| 4000 | FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, and Disney. | FoxNews, CNN, ESPN, New York Times, Time magazine, Huffington Post Weird News, The Guardian, Cartoon Network, Cooking Light, Home Cooking Adventure, Justin Bieber, Nickelodeon, Spongebob, and Disney. |

## Q015

**What are the baselines?**

[UTCNN: a Deep Learning Model of Stance Classificationon on Social Media Text](https://arxiv.org/pdf/1611.03599) · [arXiv](https://arxiv.org/abs/1611.03599)

- **Human reference 1** — SVM with unigram, bigram, and trigram features, SVM with average word embedding, SVM with average transformed word embeddings, CNN, ecurrent Convolutional Neural Networks, SVM and deep learning models with comment information
- **Human reference 2** — SVM with unigram, bigram, trigram features, with average word embedding, with average transformed word embeddings, CNN and RCNN, SVM, CNN, RCNN with comment information

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | SVM with unigram, bigram, and trigram features; SVM with average word embeddings; SVM with average transformed word embeddings; CNN; RCNN; and the above SVM and deep-learning models augmented with comment information. | 1) SVM with unigram, bigram, and trigram features 2) SVM with averaged word embeddings 3) SVM with averaged transformed word embeddings 4) CNN 5) Recurrent Convolutional Neural Network (RCNN) 6) The above SVM and deep-learning models augmented with comment information 7) UTCNN without user information 8) UTCNN without the LDA/topic model 9) UTCNN without comments, using only user and topic information |
| 2000 | SVM with unigram, bigram, and trigram features; SVM with averaged word embeddings; SVM with averaged transformed word embeddings; CNN; RCNN; and the SVM and deep-learning models augmented with comment information. | SVMs with unigram/bigram/trigram features, average word embeddings, and average transformed word embeddings; CNN; RCNN; versions of these SVM and deep-learning models with comment information; UTCNN without user information; UTCNN without the LDA/topic model; and UTCNN without comments. |
| 4000 | SVM with unigram, bigram, and trigram features; SVM with averaged word embeddings; SVM with averaged transformed word embeddings; CNN; RCNN; and the above SVM and deep-learning models augmented with comment information. | SVMs with unigram/bigram/trigram features, average word embeddings, and average transformed word embeddings; CNN; RCNN; versions of these SVM and deep-learning models augmented with comment information; UTCNN without user information; UTCNN without the LDA/topic model; and UTCNN without comments. |

## Q016

**Does their framework automatically optimize for hyperparameters?**

[Toward Multilingual Neural Machine Translation with Universal Encoder and Decoder](https://arxiv.org/pdf/1611.04798) · [arXiv](https://arxiv.org/abs/1611.04798)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | No | No |
| 2000 | No | Unanswerable |
| 4000 | No | No |

## Q017

**What datasets are used to evaluate this paper?**

[Knowledge Graph Representation with Jointly Structural and Textual Encoding](https://arxiv.org/pdf/1611.08661) · [arXiv](https://arxiv.org/abs/1611.08661)

- **Human reference 1** — WordNet BIBREF0, Freebase BIBREF1, WN18 (a subset of WordNet) BIBREF24 , FB15K (a subset of Freebase) BIBREF2

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). |
| 2000 | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). |
| 4000 | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). | WN18 (a subset of WordNet) and FB15K (a subset of Freebase). |

## Q018

**By how much do they improve the efficacy of the attention mechanism?**

[Improving the Performance of Neural Machine Translation Involving Morphologically Rich Languages](https://arxiv.org/pdf/1612.02482) · [arXiv](https://arxiv.org/abs/1612.02482)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They report that morphological segmentation improved the efficacy of the attention mechanism, but do not quantify the improvement. | Unanswerable |
| 2000 | The paper states that morphological segmentation improved the efficacy of the attention mechanism, but does not quantify by how much. | The evidence states that morphological segmentation improved the efficacy of the attention mechanism, but does not quantify by how much. |
| 4000 | Unanswerable | Unanswerable |

## Q019

**How many users do they look at?**

[Predicting the Industry of Users on Social Media](https://arxiv.org/pdf/1612.08205) · [arXiv](https://arxiv.org/abs/1612.08205)

- **Human reference 1** — 22,880 users
- **Human reference 2** — 20,000

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Over 20,000 American users. | 22,880 users. |
| 2000 | 22,880 users. | 22,880 users. |
| 4000 | 22,880 users. | 22,880 users. |

## Q020

**What dataset do they use to evaluate their method?**

[Distinguishing Antonyms and Synonyms in a Pattern-based Neural Network](https://arxiv.org/pdf/1701.02962) · [arXiv](https://arxiv.org/abs/1701.02962)

- **Human reference 1** — antonym and synonym pairs, collected from WordNet BIBREF9 and Wordnik
- **Human reference 2** — English Wikipedia dump from June 2016

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | English Wikipedia dump from June 2016. | Large-scale antonym and synonym word-pair data previously used by Nguyen, originally collected from WordNet and Wordnik. They use a balanced 1:1 antonym-to-synonym ratio, with 70% training, 25% test, and 5% validation splits. |
| 2000 | They use large-scale antonym and synonym word pairs originally collected from WordNet and Wordnik, previously used by Nguyen et al. Pairs must have at least five extracted corpus patterns, with patterns occurring fewer than five times filtered out. The dataset is balanced 1:1 between antonym (positive) and synonym (negative) pairs and split randomly into 70% training, 25% test, and 5% validation sets. | Large-scale antonym and synonym word pairs previously used by Nguyen (2016), originally collected from WordNet and Wordnik. Pairs were retained if they had at least five extracted corpus patterns, with a 1:1 antonym-to-synonym ratio, split randomly into 70% training, 25% testing, and 5% validation. |
| 4000 | Large-scale antonym and synonym word pairs previously used by Nguyen:16, originally collected from WordNet and Wordnik. Pairs were retained if they had at least five extracted corpus patterns (each occurring at least five times), with a 1:1 antonym-to-synonym ratio, and randomly split into 70% training, 25% test, and 5% validation. | Large-scale antonym and synonym word pairs previously used by Nguyen, originally collected from WordNet and Wordnik. The dataset is balanced 1:1 between antonym (positive) and synonym (negative) pairs and randomly split into 70% training, 25% test, and 5% validation. |

## Q021

**What kind of stylistic features are obtained?**

[Harnessing Cognitive Features for Sarcasm Detection](https://arxiv.org/pdf/1701.05574) · [arXiv](https://arxiv.org/abs/1701.05574)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Lexical, implicit incongruity, explicit incongruity, readability, word count, and gaze-based features derived from fixations, forward saccades, skips, regressions, and saliency graphs. | Lexical, implicit incongruity, and explicit incongruity features, along with readability and word count. |
| 2000 | Unanswerable | Stylistic patterns, including emoticons and laughter expressions such as “lol”. |
| 4000 | Unanswerable | Stylistic patterns, including emoticons and laughter expressions such as “lol.” |

## Q022

**What traditional linguistics features did they use?**

[Harnessing Cognitive Features for Sarcasm Detection](https://arxiv.org/pdf/1701.05574) · [arXiv](https://arxiv.org/abs/1701.05574)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Lexical, implicit incongruity, and explicit incongruity features, along with readability and word count. |
| 2000 | Unanswerable | Lexical features, implicit incongruity features, explicit incongruity features, readability, and word count. |
| 4000 | Lexical features; implicit- and explicit-incongruity features; stylistic features; readability; and word count. | Unigrams, pragmatic features, stylistic patterns, situational-disparity patterns, and hashtag interpretations. |

## Q023

**which neural embedding model works better?**

[Learning Concept Embeddings for Efficient Bag-of-Concepts Densification](https://arxiv.org/pdf/1702.03342) · [arXiv](https://arxiv.org/abs/1702.03342)

- **Human reference 1** — the CRX model
- **Human reference 2** — 3C model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CRC performs best; 3C is competitive and achieves close F1 scores at fewer dimensions in some settings. | Unanswerable |
| 2000 | CRC performs best; 3C is competitive and achieves close F1 scores at fewer dimensions. | Unanswerable |
| 4000 | The Concept Raw Context (CRC) model works better overall, giving the best F1 scores on the fine-grained classification tasks and outperforming the 3C model on both coarse-grained tasks. | CRC performs better overall; it achieves the best F1 scores on the fine- and coarse-grained dataless classification tasks. 3C is competitive and more computationally efficient. |

## Q024

**how small of a dataset did they train on?**

[Deep LSTM for Large Vocabulary Continuous Speech Recognition](https://arxiv.org/pdf/1703.07090) · [arXiv](https://arxiv.org/abs/1703.07090)

- **Human reference 1** — 1000 hours data
- **Human reference 2** — 23085 hours of data

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | About 14% of the full training dataset, approximately 1,000 hours for sMBR training. | A small part of the dataset; no specific size is given. |
| 2000 | 1000 hours of data, about 14% of the full training dataset. | Only a small part of the dataset; for Amap transfer learning, 1,000 hours (about 14% data usage). |
| 4000 | 1000 hours (about 14% of the 7300-hour Amap training dataset). | They trained transfer learning with sMBR on 1,000 hours of data, about 14% of the 7,300-hour full-training dataset. |

## Q025

**What datasets are used to assess the performance of the system?**

[Topic Identification for Speech without ASR](https://arxiv.org/pdf/1703.07476) · [arXiv](https://arxiv.org/abs/1703.07476)

- **Human reference 1** — Switchboard Telephone Speech Corpus BIBREF21, LORELEI (Low Resource Languages for Emergent Incidents) Program
- **Human reference 2** — LORELEI datasets of Uzbek, Mandarin and Turkish

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Switchboard and DARPA LORELEI low-resource speech data for Turkish, Uzbek, and Mandarin. | Single-label and multi-label spoken document classification tasks. |
| 2000 | Switchboard and the DARPA LORELEI corpora for Turkish, Uzbek, and Mandarin. | Switchboard Telephone Speech Corpus: a 35.7-hour development set with 360 conversation sides across six topics, and a 61.6-hour evaluation set with 600 conversation sides across a different six topics. |
| 4000 | Switchboard single-label topic classification and DARPA LORELEI multi-label speech corpora in Turkish, Uzbek, and Mandarin. | Switchboard Telephone Speech Corpus for single-label classification, and DARPA LORELEI speech corpora in Turkish, Uzbek, and Mandarin for multi-label classification. |

## Q026

**What baseline model is used?**

[Automated News Suggestions for Populating Wikipedia Entity Pages](https://arxiv.org/pdf/1703.10344) · [arXiv](https://arxiv.org/abs/1703.10344)

- **Human reference 1** — For Article-Entity placement, they consider two baselines: the first one using only salience-based features, and the second baseline checks if the entity appears in the title of the article. For Article-Section Placement, they consider two baselines: the first picks the section with the highest lexical similarity to the article, and the second one picks the most frequent section.
- **Human reference 2** — B1. The first baseline uses only the salience-based features by Dunietz and Gillick BIBREF11 ., B2. The second baseline assigns the value relevant to a pair INLINEFORM0 , if and only if INLINEFORM1 appears in the title of INLINEFORM2 . , S1: Pick the section from template INLINEFORM0 with the highest lexical similarity to INLINEFORM1 : S1 INLINEFORM2, S2: Place the news into the most frequent section in INLINEFORM0

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | B1 and B2. | S1: highest lexical-similarity section; S2: most frequent section. |
| 2000 | S1 selects the template section with highest lexical similarity; S2 places news in the most frequent template section. | S1: highest lexical-similarity template section; S2: most frequent template section. |
| 4000 | B1 uses only salience-based features; B2 labels a news–entity pair relevant only if the entity appears in the news title. For article–section placement, S1 selects the template section with highest lexical similarity, and S2 selects the most frequent template section. | S1: highest lexical-similarity section; S2: most frequent section. |

## Q027

**What type of evaluation is proposed for this task?**

[Bringing Structure into Summaries: Crowdsourcing a Benchmark Corpus of Concept Maps](https://arxiv.org/pdf/1704.04452) · [arXiv](https://arxiv.org/abs/1704.04452)

- **Human reference 1** — Answer with content missing: (Evaluation Metrics section) Precision, Recall, F1-scores, Strict match, METEOR, ROUGE-2

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Extrinsic evaluation in the task of summary evaluation, correlating proposition-importance-based peer summary scores with manual responsiveness scores. | An evaluation protocol for concept-map-based multi-document summarization. |
| 2000 | An evaluation protocol with a baseline is proposed. | An evaluation protocol is proposed, but its type is not specified in the provided evidence. |
| 4000 | Evaluation protocol with a baseline method. | An evaluation protocol with a baseline system and evaluation scripts for concept-map-based multi-document summarization. |

## Q028

**What baseline system is proposed?**

[Bringing Structure into Summaries: Crowdsourcing a Benchmark Corpus of Concept Maps](https://arxiv.org/pdf/1704.04452) · [arXiv](https://arxiv.org/abs/1704.04452)

- **Human reference 1** — Answer with content missing: (Baseline Method section) We implemented a simple approach inspired by previous work on concept map generation and keyphrase extraction.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A graph-based concept-map summarization baseline that selects and connects important Open IE propositions into a summary concept map. | A graph-based method that extracts concept-relation propositions from the documents, ranks them using importance annotations, and selects the highest-ranked propositions to form a concept map. |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q029

**What they use in their propsoed framework?**

[Improved Neural Relation Detection for Knowledge Base Question Answering](https://arxiv.org/pdf/1704.06194) · [arXiv](https://arxiv.org/abs/1704.06194)

- **Human reference 1** — break the relation names into word sequences, relation-level and word-level relation representations, bidirectional LSTMs (BiLSTMs), residual learning method
- **Human reference 2** — break the relation names into word sequences for question-relation matching, build both relation-level and word-level relation representations, use deep bidirectional LSTMs (BiLSTMs) to learn different levels of question representations, residual learning method for sequence matching, a simple KBQA implementation composed of two-step relation detection

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A constraint detection step based on text matching, viewed as entity-linking on a KB sub-graph. | They use a hierarchical matching framework that matches questions to both relation names (relation-level) and relation word sequences (word-level), with BiLSTM encoders and residual learning. |
| 2000 | They use an existing entity linker, hierarchical residual BiLSTM (HR-BiLSTM) relation detection, entity re-ranking based on relation scores, core-chain generation, and text-matching-based constraint detection on a KB sub-graph. | They use hierarchical matching between the input question and both relation-level representations (relation names as single tokens) and word-level representations (tokenized relation names), implemented with a residual BiLSTM architecture (HR-BiLSTM). |
| 4000 | They use a Hierarchical Residual BiLSTM (HR-BiLSTM) relation detector, performing hierarchical matching between question representations and KB relation names/words, with residual shortcut connections. Their KBQA pipeline uses existing entity linking, entity re-ranking based on relation scores, relation/core-chain detection, query generation, and text-matching-based constraint detection. | They use hierarchical matching between question and relation representations at both word level and relation-name level, encoded with deep BiLSTMs and residual learning. The KBQA pipeline uses two-step relation detection: relation-based entity re-ranking, then relation detection with the topic entity mention replaced by “&lt;e&gt;”, followed optionally by constraint detection. |

## Q030

**What datasets are used?**

[A Hybrid Architecture for Multi-Party Conversational Systems](https://arxiv.org/pdf/1705.01214) · [arXiv](https://arxiv.org/abs/1705.01214)

- **Human reference 1** — Custom dataset with user questions; set of documents, twitter posts and news articles, all related to finance.
- **Human reference 2** — a self-collected financial intents dataset in Portuguese

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A finance-domain corpus of 246,945 documents: 184,001 Twitter posts and 62,949 news articles, containing 63,270,124 word occurrences and 97,616 distinct words; and an intent-classification training set of 415 samples across 37 intent classes. | Unanswerable |
| 2000 | A finance-domain dataset of 246,945 documents: 184,001 Twitter posts and 62,949 news articles; 63,270,124 word occurrences and 97,616 distinct words. The intent training set contains 37 intent classes and 415 samples. | Unanswerable |
| 4000 | Switchboard dataset; Dialog State Tracking Challenge (DSTC) task sets, including restaurant and travel information; 246,945 finance-related documents (184,001 Twitter posts and 62,949 news articles); and a 415-sample, 37-intent-class Portuguese financial training set. | Switchboard dataset: transcripts of spoken, unconstrained dialogues. Dialog State Tracking Challenge (DSTC) task sets: constrained domains including restaurant and travel information. |

## Q031

**What is the state of the art described in the paper?**

[A Hybrid Architecture for Multi-Party Conversational Systems](https://arxiv.org/pdf/1705.01214) · [arXiv](https://arxiv.org/abs/1705.01214)

- **Human reference 1** — ELIZA, PARRY, A.L.I.C.E., Cleverbot

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The paper describes conversational systems in terms of types of interactions, architectures, and context reasoning. It highlights ELIZA (1966), PARRY (early 1970s), A.L.I.C.E. (1995), and Cleverbot (1997–2014). ELIZA acted as a psychotherapist using reflected responses; PARRY was reported as the first system to pass the Turing test, with psychiatrists identifying it correctly 48% of the time; A.L.I.C.E. used AIML and had over 40,000 knowledge categories but could not pass the Turing test; and Cleverbot passed a 2011 Turing Test. | Current chatbot engines do not properly handle group chats with many users and chatbots. There is a lack of methods and tools for designing and engineering coordination and mediation among chatbots and humans in multi-party conversations. |
| 2000 | The paper describes the state of the art in conversational systems through three perspectives: types of interactions, types of architecture, and types of context reasoning, consolidated and compared in a table. It discusses historical systems including ELIZA, PARRY, A.L.I.C.E., and Cleverbot. | The state of the art for chatbots in multiparty conversations is a combination of chatbot-creation research and multi-agent-system coordination or governance research. However, there is a lack of solutions for multiparty-aware or governed chatbots. Most existing chatbot deployments and toolkits support dyadic dialogue, with a single chatbot replying to a single user, and do not coordinate effectively among many chat members. |
| 4000 | The paper describes conversational systems’ state of the art from three perspectives: types of interactions, types of architecture, and types of context reasoning. Most chatbot deployments are dyadic dialogues between one chatbot and one user, while existing chatbot engines do not properly handle group chats with many users and chatbots. Early systems include ELIZA (1966), PARRY (early 1970s), A.L.I.C.E. (1995), and Cleverbot (1997–2014). | The state of the art combines chatbot creation research with coordination/governance research for multi-agent systems. Most chatbot deployments and early toolkits assume dyadic dialogue, where a user utterance is followed by a chatbot reply; most existing chatbots are dyadic and lack multiparty coordination. Multiparty turn-taking research exists mainly for speech, including a probabilistic model, but the paper reports no work modeling turn-taking in textual chats. Multi-agent coordination research generally uses structured, formal messages rather than natural dialogue. There is a lack of solutions for multiparty-aware or governed chatbots and for coordination laws integrated with natural language. |

## Q032

**What tasks do they experiment with?**

[Dynamic Compositional Neural Networks over Tree Structure](https://arxiv.org/pdf/1705.04153) · [arXiv](https://arxiv.org/abs/1705.04153)

- **Human reference 1** — text classification and text semantic matching
- **Human reference 2** — text classification and text semantic matching

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Two typical NLP tasks involving six datasets; the specific tasks are not provided. | Five text classification tasks and one semantic matching task. |
| 2000 | Text classification and text semantic matching. Text classification uses SST, MR, QC, SUBJ, and idiom-enhanced sentiment classification (IE). | Five text classification tasks and one semantic matching task. |
| 4000 | Text classification and text semantic matching. | Five text classification tasks and one text semantic matching task. |

## Q033

**What is the difference of the proposed model with a standard RNN encoder-decoder?**

[Natural Language Generation for Spoken Dialogue System using RNN Encoder-Decoder Networks](https://arxiv.org/pdf/1706.00139) · [arXiv](https://arxiv.org/abs/1706.00139)

- **Human reference 1** — Introduce a "Refinement Adjustment LSTM-based component" to the decoder

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It adds an Aligner/RALSTM component that selects, aggregates, aligns and controls semantic elements from the encoded meaning representation, and tracks retained feature values during decoding, whereas a standard RNN encoder-decoder directly encodes inputs and decodes outputs. | The proposed RALSTM decoder differs by adding a Refinement gate that refines each input token using the dialogue-act representation and previous hidden state, conditioning LSTM gates and memory on the dialogue-act representation, and adding an Adjustment gating cell to control a dialogue-act vector during generation. |
| 2000 | The proposed model encodes slot-value pairs with a Bi-LSTM, uses an attention-based Aligner to select and aggregate semantic elements, and uses an RALSTM decoder with Refinement and Adjustment cells to control semantic information during generation. A standard RNN encoder-decoder does not include these attention-based semantic alignment and slot-value retention/control mechanisms. | The proposed model uses a semantic RALSTM decoder with a Refinement gate that conditions input tokens on the attentive dialogue-act representation and previous hidden state, and an Adjustment gate that tracks generated versus remaining dialogue-act information and contributes it to the output. A standard RNN encoder-decoder lacks these dialogue-act-specific refinement and adjustment mechanisms. |
| 4000 | The proposed model extends a standard attentional RNN encoder-decoder by introducing an RALSTM decoder component with a Refinement Cell and an Adjustment Cell. The Refinement Cell selects and aggregates attentive semantic information before the LSTM, while the Adjustment Cell gates the dialogue-act feature vector to control information flow and prevent redundant slot-value repetitions. | The proposed model extends a standard attentional RNN encoder-decoder with an RALSTM decoder. RALSTM uses a Refinement gate to condition/refine input tokens using the attentive dialogue-act representation and previous hidden state, modifies LSTM memory with this semantic gate, and adds an Adjustment gate that tracks remaining dialogue-act information and contributes it to the output. This controls semantic-element selection, aggregation, and realization during generation. |

## Q034

**Which evaluation methods are used?**

[Text Summarization using Abstract Meaning Representation](https://arxiv.org/pdf/1706.01678) · [arXiv](https://arxiv.org/abs/1706.01678)

- **Human reference 1** — Quantitative evaluation methods using ROUGE, Recall, Precision and F1.
- **Human reference 2** — standard ROGUE metric, Recall, Precision and INLINEFORM0 scores for ROGUE-1, INLINEFORM2 scores for ROGUE-2 and ROGUE-L

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | ROGUE-1, ROGUE-2, and ROGUE-L metrics (including recall, precision, and F1 for ROGUE-2 and ROGUE-L), plus human evaluation scoring readability and information contained on a 1–10 scale. | ROGUE metric and Lead-3 baseline. |
| 2000 | ROGUE metrics: ROGUE-1 Recall, Precision and F-score; ROGUE-2 and ROGUE-L F-scores. Human evaluation scored readability and information contained from 1 to 10. | ROGUE metrics: ROGUE-1 recall, precision and F1; ROGUE-2 F1; and ROGUE-L F1. Human evaluation was also used to assess generated summaries. |
| 4000 | ROGUE metrics (ROGUE-1 recall, precision and F-scores; ROGUE-2 and ROGUE-L F-scores) and human evaluation of readability and information contained, scored from 1 to 10. | ROGUE metrics: ROGUE-1 recall, precision and F1; ROGUE-2 F1; and ROGUE-L F1. Human evaluation also rates readability and information content on a 1–10 scale. |

## Q035

**What was their system's performance?**

[Measuring Offensive Speech in Online Political Discourse](https://arxiv.org/pdf/1706.01875) · [arXiv](https://arxiv.org/abs/1706.01875)

- **Human reference 1** — accuracy and F1-score of 89.6% and 89.2%, respectively
- **Human reference 2** — accuracy and F1-score of 89.6% and 89.2%, respectively

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Accuracy: 89.6%; F1-score: 89.2% on the holdout set. With high-confidence samples, precision exceeded 95% and recall exceeded 85%. | Unanswerable |
| 2000 | Accuracy 89.6% and F1-score 89.2% on the holdout set. With high-confidence samples, precision exceeded 95% and recall exceeded 85%. | Accuracy 89.6% and F1-score 89.2% on the holdout set. With high-confidence samples, precision exceeded 95% and recall exceeded 85%. |
| 4000 | The selected random-forest classifier achieved 89.6% accuracy and 89.2% F1-score on the holdout set. For high-confidence samples (≥70% annotator agreement), it achieved over 95% precision and over 85% recall. | The selected random-forest classifier achieved 89.6% accuracy and an 89.2% F1-score on the holdout set. With high-confidence labels (≥70% annotator agreement), it achieved over 95% precision and over 85% recall. |

## Q036

**What classifier did they use?**

[Measuring Offensive Speech in Online Political Discourse](https://arxiv.org/pdf/1706.01875) · [arXiv](https://arxiv.org/abs/1706.01875)

- **Human reference 1** — Random Forest

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A 100-estimator entropy-based splitting random forest classifier. | 100-estimator entropy-based splitting random forest classifier |
| 2000 | 100-estimator entropy-based splitting random forest classifier. | 100-estimator entropy-based splitting random forest classifier. |
| 4000 | A 100-estimator entropy-based splitting random forest classifier. | A 100-estimator entropy-based splitting random forest classifier. |

## Q037

**how is model compactness measured?**

[Massively Multilingual Neural Grapheme-to-Phoneme Conversion](https://arxiv.org/pdf/1708.01464) · [arXiv](https://arxiv.org/abs/1708.01464)

- **Human reference 1** — Using file size on disk
- **Human reference 2** — 15.4 MB

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Model compactness is measured by model size in megabytes: LangID-High is 15.4 MB versus 197.5 MB for the combined high-resource wFST models. | Model compactness is measured by model size in MB: LangID-High is 15.4 MB versus 197.5 MB for the combined high-resource wFST models. |

## Q038

**What hierarchical modelling approach is used?**

[Structured Embedding Models for Grouped Data](https://arxiv.org/pdf/1709.10367) · [arXiv](https://arxiv.org/abs/1709.10367)

- **Human reference 1** — the group-specific embedding representations are tied through a global embedding

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A hierarchical embedding structure that ties group-specific embedding representations through global embedding vectors, sharing statistical strength among per-group variables. | Group-specific embedding vectors are tied through a global embedding using hierarchical modeling. |
| 2000 | A hierarchical embedding structure ties group-specific embedding representations through a global embedding, sharing statistical strength among per-group variables. | A hierarchical embedding structure ties each group-specific embedding to a global embedding through a common prior distribution, sharing statistical strength across groups. It is fit by maximizing the objective over the group-specific embeddings, global embeddings, and hyperparameters using stochastic gradient ascent. |
| 4000 | A hierarchical embedding structure ties group-specific embedding representations through global embedding vectors, sharing statistical strength across groups. Each group-specific embedding is assumed to follow a distribution centered on the corresponding global embedding, with a fixed hyperparameter controlling the regularization; context vectors are shared across groups. | A hierarchical embedding structure ties group-specific embedding vectors through a global embedding, assuming each group-specific embedding is drawn from a distribution centered on the global embedding with a fixed hyperparameter. Context vectors are shared across groups. |

## Q039

**What experiments are used to demonstrate the benefits of this approach?**

[Structured Embedding Models for Grouped Data](https://arxiv.org/pdf/1709.10367) · [arXiv](https://arxiv.org/abs/1709.10367)

- **Human reference 1** — On each dataset, we compare four approaches based on sefe with two efe BIBREF10 baselines. All are fit using sgd BIBREF34 . In particular, we compare the following methods:
- **Human reference 2** — Calculate test log-likelihood on the three considered datasets

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Experiments on ArXiv papers grouped by section, U.S. Congressional speeches grouped by home state and political party, and grocery-store market basket data grouped by season. | Empirical studies of U.S. Congressional speeches, ArXiv abstracts, and grocery shopping baskets. |
| 2000 | Experiments on U.S. Congressional speeches grouped by home state and political party, ArXiv papers grouped by section/discipline, and large grocery-store market-basket data grouped by season. | Experiments on U.S. Congressional speeches, ArXiv abstracts by section, and grocery-store shopping baskets grouped by season. |
| 4000 | Empirical studies on ArXiv paper abstracts grouped by section, U.S. Senate speeches grouped by home state and political party, and grocery shopping baskets grouped by season/month. | Empirical studies on U.S. Congressional speeches grouped by state and political party, ArXiv abstracts grouped by section/discipline, and grocery shopping baskets grouped by season or month. |

## Q040

**What datasets are used?**

[What does Attention in Neural Machine Translation Pay Attention to?](https://arxiv.org/pdf/1710.03348) · [arXiv](https://arxiv.org/abs/1710.03348)

- **Human reference 1** — WMT15 German-to-English, RWTH German-English dataset
- **Human reference 2** — RWTH German-English dataset

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | WMT15 German-to-English training data; standard WMT test sets; RWTH German-English dataset with human alignments. | RWTH German-English dataset, including its manual word alignments. |
| 2000 | WMT15 German-to-English training data and the RWTH German-English dataset with manual human alignments. | RWTH German-English dataset (manual alignments) and WMT15 German-to-English training data. |
| 4000 | WMT15 German-to-English training data and the RWTH German-English dataset with manual alignments. | WMT15 German-to-English training data and the RWTH German-English dataset with manual alignments. |

## Q041

**How do they compare lexicons?**

[Crowdsourcing for Beyond Polarity Sentiment Analysis A Pure Emotion Lexicon](https://arxiv.org/pdf/1710.04203) · [arXiv](https://arxiv.org/abs/1710.04203)

- **Human reference 1** — Human evaluators were asked to evaluate on a scale from 1 to 5 the validity of the lexicon annotations made by the experts and crowd contributors.
- **Human reference 2** — 1000 term groups based on the number of total annotations(200 term groups with 2 total annotations, 200 term groups with 3 total annotations, and so on up to term groups with 6 total annotations)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They compare crowd and expert evaluations of the lexicon to assess overall lexicon quality and the crowd’s evaluation capabilities. | They compare crowd and expert evaluations of the lexicon to assess overall lexicon quality and the crowd’s evaluation capability. |
| 2000 | They compare crowd evaluations of the lexicon with evaluations by expert linguists to assess lexicon quality and the crowd’s evaluation capability. | They compare lexicon quality by having both the crowd and linguistic experts evaluate the existing annotations, then comparing the crowd evaluations with expert evaluations. |
| 4000 | They compare their lexicon with existing lexicons such as NRC by measuring overlap, finding 40% common terms. | They compare their crowdsourced lexicon with crowd and expert evaluations to assess quality and crowd evaluation capability. They also compare it with existing lexicons such as NRC, finding a moderate 40% overlap in common terms. |

## Q042

**How do they deal with unknown distribution senses?**

[How big is big enough? Unsupervised word sense disambiguation using a very large corpus](https://arxiv.org/pdf/1710.07960) · [arXiv](https://arxiv.org/abs/1710.07960)

- **Human reference 1** — The Näive-Bayes classifier is corrected so it is not biased to most frequent classes
- **Human reference 2** — Bayesian classifier has been modified, removing the bias towards frequent labels in the training data

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They modify the naïve Bayesian classifier to account for an unknown distribution of senses. | They modify the naïve Bayesian classifier to remove bias toward senses with more training data. |
| 2000 | They modify the naïve Bayesian classifier to account for an unknown distribution of senses. | They modify the naïve Bayesian classifier to remove its bias toward senses with more training data, adjusting it for unknown a priori sense probabilities. |
| 4000 | They modify the naïve Bayesian classifier to remove its bias toward senses with more training data, accounting for unknown a priori sense probabilities. | They modify the naïve Bayesian classifier by omitting the factor reflecting class priors from relative-occurrence counts, removing bias toward senses with more training data. With no context features, all senses are treated as equally probable. |

## Q043

**What is the average length of the sentences?**

[Mining Supervisor Evaluation and Peer Feedback in Performance Appraisals](https://arxiv.org/pdf/1712.00991) · [arXiv](https://arxiv.org/abs/1712.00991)

- **Human reference 1** — 15.5
- **Human reference 2** — average:15.5

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 15.5 words | 15.5 words per sentence. |
| 2000 | 15.5 words | 15.5 words per sentence. |
| 4000 | 15.5 words | 15.5 words per sentence. |

## Q044

**What evaluation metrics are looked at for classification tasks?**

[Mining Supervisor Evaluation and Peer Feedback in Performance Appraisals](https://arxiv.org/pdf/1712.00991) · [arXiv](https://arxiv.org/abs/1712.00991)

- **Human reference 1** — Precision, Recall, F-measure, accuracy
- **Human reference 2** — Precision, Recall and F-measure

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Overall accuracy. |
| 2000 | Unanswerable | Overall accuracy; ROUGE unigram F1 score for summary evaluation. |
| 4000 | Accuracy; precision, recall, and F-measure. | Accuracy, precision, recall, and F-measure. |

## Q045

**Which classification algorithm do they use for s2sL?**

[A Novel Approach for Effective Learning in Low Resourced Scenarios](https://arxiv.org/pdf/1712.05608) · [arXiv](https://arxiv.org/abs/1712.05608)

- **Human reference 1** — MLP
- **Human reference 2** — MLP

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Modified multilayer perceptron (MLP) classifier. | Modified multilayer perceptron (s2s-MLP), trained with the Adam optimizer. |
| 2000 | Modified multilayer perceptron (s2s-MLP), trained with the Adam optimizer. | Modified multilayer perceptron (s2s-MLP), trained with the Adam optimizer. |
| 4000 | Modified multilayer perceptron (s2s-MLP). | Modified multilayer perceptron (MLP), referred to as s2s-MLP. |

## Q046

**What cyberbulling topics did they address?**

[Deep Learning for Detecting Cyberbullying Across Multiple Social Media Platforms](https://arxiv.org/pdf/1801.06482) · [arXiv](https://arxiv.org/abs/1801.06482)

- **Human reference 1** — personal attack, racism, and sexism
- **Human reference 2** — racism, sexism, personal attack, not specifically about any single topic

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Personal attack, racism, and sexism. | personal attack, racism, and sexism |
| 2000 | Personal attack, racism, and sexism. Formspring was not specific to a single topic. | Personal attack, racism, sexism, and Formspring content not limited to a single topic. |
| 4000 | Personal attack, racism, and sexism. Formspring was not specific to any single topic; Twitter covered racism and sexism; Wikipedia covered personal attack. | Personal attack, racism, and sexism. Formspring was not specific to a single topic. |

## Q047

**How do they score phrasal compositionality?**

[Paraphrase-Supervised Models of Compositionality](https://arxiv.org/pdf/1801.10293) · [arXiv](https://arxiv.org/abs/1801.10293)

- **Human reference 1** — Spearman's INLINEFORM0 between phrasal similarities derived from our compositional functions and the human annotators

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They score a phrase’s relative compositionality by computing the likelihood of its surrounding context given its paraphrase-learned phrasal representation, using the average log-likelihood over context words or perplexity in practice. | They score compositionality on a continuum, using Spearman correlation with human compositionality ratings. Their context-dependent approach estimates compositionality from the likelihood of surrounding context words given a phrase representation; they compare it with context-independent methods. |
| 2000 | They score it context-dependently by computing the likelihood of surrounding context words given a phrase’s paraphrase-learned compositional representation, using average log-likelihood or perplexity over context words. A phrase is more compositional when its representation is predictive of its context. | They score compositionality on a continuum, using phrase representations computed by learned compositional functions. Their context-dependent method estimates compositionality from the likelihood of surrounding context words given the phrase representation; they compare this with context-independent methods. Evaluation uses Spearman’s ρ against averaged human compositionality judgments. |
| 4000 | They score it by the likelihood (or averaged log-likelihood/perplexity) of surrounding context words given a phrase representation learned from paraphrase-supervised compositional functions. A phrase is more compositional when its representation better predicts its context. They also compare a context-independent type-level score based on cosine similarities between constituent-word and composed-phrase vectors. | They score compositionality on a continuum using phrase representations computed by learned compositional functions. A context-independent type-level score averages cosine similarities between constituent-word vectors and the phrase vector. Their context-dependent token-level model instead scores a phrase by the likelihood (or average log-likelihood/perplexity) of its surrounding context words given the phrase representation: compositional phrases should better predict their context, while non-compositional uses should not. |

## Q048

**What does a node in the network approach repesent?**

[Disunited Nations? A Multiplex Network Approach to Detecting Preference Affinity Blocs using Texts and Votes](https://arxiv.org/pdf/1802.00396) · [arXiv](https://arxiv.org/abs/1802.00396)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A state. | A state (country) that voted and delivered a General Debate statement. |
| 2000 | A state. | A state. |
| 4000 | A state. | A state. |

## Q049

**Which dataset do they use?**

[Disunited Nations? A Multiplex Network Approach to Detecting Preference Affinity Blocs using Texts and Votes](https://arxiv.org/pdf/1802.00396) · [arXiv](https://arxiv.org/abs/1802.00396)

- **Human reference 1** — corpus of state speeches delivered during the annual UN General Debate
- **Human reference 2** — corpus of state speeches delivered during the annual UN General Debate

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The newly released UN General Debate Corpus, containing every country statement in the UN General Debate between 1970 and 2014. | The Correlates of War Militarized Interstate Dispute dataset (MID v4.1) for conflict onset, UN roll-call vote data, and a corpus of annual UN General Debate speeches. |
| 2000 | The newly released UN General Debate Corpus, containing every country statement in the UN General Debate from 1970 to 2014. | UN General Debate speeches corpus, UN roll-call vote data, and the Correlates of War Militarized Interstate Dispute dataset (v4.1). |
| 4000 | UN General Debate Corpus, containing every country statement in the UN General Debate from 1970 to 2014; UNGA voting data; and Correlates of War Militarized Interstate Dispute (MID) dataset v4.1 for conflict onset. | They use the UN General Debate Corpus, containing every country statement in the UN General Debate from 1970 to 2014, together with UN General Assembly roll-call voting data. |

## Q050

**In what way does LiLi imitate how humans acquire knowledge and perform inference during an interactive conversation?**

[Towards a Continuous Knowledge Learning Engine for Chatbots](https://arxiv.org/pdf/1802.06024) · [arXiv](https://arxiv.org/abs/1802.06024)

- **Human reference 1** — newly acquired facts are retained in the KB and used in inference for future queries, and that the accumulated knowledge in addition to the updated KB including past inference performances are leveraged to guide future interaction and learning
- **Human reference 2** — Whenever we encounter an unknown concept or relation while answering a query, we perform inference using our existing knowledge. If our knowledge does not allow us to draw a conclusion, we typically ask questions to others to acquire related knowledge and use it in inference.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It performs inference from existing knowledge when encountering unknown concepts or relations; if it cannot conclude, it asks questions to acquire related knowledge and uses the answers in inference, interleaving processing and interactive actions while retaining acquired facts for future queries. | LiLi acquires missing knowledge interactively by asking users for clues or links to connect unknown entities and complete missing paths, then retains this knowledge and uses learned query-specific inference strategies and prediction models to perform inference. |
| 2000 | LiLi performs inference using existing knowledge when encountering an unknown concept or relation; if it cannot draw a conclusion, it asks users questions to acquire related knowledge, uses that knowledge in inference, retains it in the KB, and leverages accumulated knowledge and past inference performance for future interactions and queries. | LiLi imitates humans by interactively asking for clues about unknown relations and links connecting unknown entities, using incomplete paths to identify missing knowledge, and guessing when users cannot answer. It retains acquired knowledge and uses it to make inference feasible and improve prediction over time. |
| 4000 | It performs inference using existing knowledge; when it cannot draw a conclusion because of unknown concepts or relations, it asks the user questions to acquire related knowledge, uses it in inference, and retains the acquired facts for future queries. | LiLi interactively acquires missing knowledge from users—asking for clues for unknown relations and links for unknown entities or incomplete paths—then uses the acquired knowledge to extract path features, train relation prediction models, and infer whether query triples belong in the knowledge base. If users cannot answer, it guesses missing links using contextual similarity. |

## Q051

**Do they inspect their model to see if their model learned to associate image parts with words related to entities?**

[Multimodal Named Entity Recognition for Short Social Media Posts](https://arxiv.org/pdf/1802.07862) · [arXiv](https://arxiv.org/abs/1802.07862)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Unanswerable |
| 2000 | No | No |
| 4000 | No | No |

## Q052

**Does their NER model learn NER from both text and images?**

[Multimodal Named Entity Recognition for Short Social Media Posts](https://arxiv.org/pdf/1802.07862) · [arXiv](https://arxiv.org/abs/1802.07862)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Yes |
| 2000 | Yes | Yes |
| 4000 | Yes | Yes |

## Q053

**what is the size of their dataset?**

[MCScript: A Novel Dataset for Assessing Machine Comprehension Using Script Knowledge](https://arxiv.org/pdf/1803.05223) · [arXiv](https://arxiv.org/abs/1803.05223)

- **Human reference 1** — 13,939

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 13,939 questions. | Approximately 2,100 texts and 14,000 questions. |
| 2000 | Approximately 2,100 texts and 14,000 questions; the final dataset comprises 13,939 questions. | Approximately 2,100 narrative texts and 14,000 questions. |
| 4000 | Approximately 2,100 texts and 14,000 questions; the final dataset contains 13,939 questions. | Approximately 2,100 texts and 13,939 questions. |

## Q054

**how was the data collected?**

[MCScript: A Novel Dataset for Assessing Machine Comprehension Using Script Knowledge](https://arxiv.org/pdf/1803.05223) · [arXiv](https://arxiv.org/abs/1803.05223)

- **Human reference 1** — The data was collected using 3 components: describe a series of pilot studies that were conducted to collect commonsense inference questions, then discuss the resulting data collection of questions, texts and answers via crowdsourcing on Amazon Mechanical Turk and gives information about some necessary postprocessing steps and the dataset validation.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Texts, questions and answers were collected via crowdsourcing on Amazon Mechanical Turk. The dataset used 110 script scenarios: 80 selected from three script collections, 20 newly created, and 10 from InScript. Workers wrote 20 child-directed stories per scenario; for the 10 InScript scenarios, 20 existing texts were randomly selected. Questions were collected independently of specific texts: workers imagined testing a child’s understanding of a scenario and wrote scenario-detail questions, including temporal and content questions, so answers would often require commonsense inference rather than literal text matching. | Texts were collected by asking workers to write child-directed stories about given activity scenarios, with 20 texts per scenario; 20 existing texts were randomly selected for each InScript scenario. Questions were collected independently from texts: 10 workers per scenario wrote 15 scenario-level questions each (3 temporal, 3 content, 3 reasoning, and 6 free), using “they” for the protagonist. For each text, 15 randomly selected questions from the same scenario were paired with it. Five participants categorized each pair as text-based, script-based, unknown, or unfitting; final labels used majority vote, and unclear/tied cases were excluded. For answerable text-based or script-based pairs, participants wrote plausible correct and incorrect answer candidates, yielding 3–5 candidate pairs per retained question. Texts, questions, and answers were spellchecked and manually reviewed; instructional texts, invalid questions, and non-neutral protagonist references were manually filtered or corrected. |
| 2000 | Texts, questions, and answers were crowdsourced on Amazon Mechanical Turk from experienced US-based workers. - 110 script scenarios were used: 80 selected from existing script collections, 20 newly created, and 10 from InScript. - Workers wrote 20 child-directed stories per scenario; for the 10 InScript scenarios, 20 existing texts per scenario were randomly selected. - Questions were collected independently of individual texts. Workers wrote 15 questions per scenario: 3 temporal, 3 content, 3 reasoning, and 6 free questions. Questions were collected from 10 participants per scenario. - For each text, 15 randomly selected questions from the same scenario were paired with it. Five workers categorized each text–question pair as text-based, script-based, unknown, or unfitting; final labels required a 3-of-5 majority. - For answerable questions, workers supplied plausible correct and incorrect answers. Candidate answers were merged/normalized and selected primarily by majority; the full dataset was then manually validated. About 11.5% of questions had at least one answer replaced, and 135 questions were removed because no suitable answer pair was available. | Texts were crowdsourced as child-oriented narratives about 110 script scenarios, with 20 texts per scenario. Questions were collected independently: 10 workers per scenario wrote 15 questions each (3 temporal, 3 content, 3 reasoning, and 6 free questions). Each text was paired with 15 randomly selected questions from the same scenario. Five workers categorized each text–question pair as text-based, script-based, unknown, or unfitting; final labels required a 3-of-5 majority. For answerable questions, agreeing workers wrote plausible correct and incorrect answer candidates. The data were post-processed by filtering instructional texts and invalid questions, spellchecking, and normalizing protagonist references to “they/their.” |
| 4000 | Texts, questions, and answers were crowdsourced on MTurk. Workers wrote child-directed narrative stories for 110 everyday script scenarios (20 texts per scenario). Separately, workers wrote 15 scenario-based questions each: 3 temporal, 3 content, 3 reasoning, and 6 free questions. Each text was paired with 15 randomly selected questions from the same scenario. Five workers categorized each text–question pair as text-based, script-based, unknown, or unfitting; answerable pairs received plausible correct and incorrect answer candidates. Final categories used a 3-of-5 majority vote. Data were manually filtered, spellchecked, pronouns normalized, and invalid questions removed. One correct answer was selected for low lexical overlap with the text, while incorrect answers were selected by majority; the complete dataset was manually validated. | Texts, scenario-based questions, and answer candidates were crowdsourced on MTurk. Workers wrote child-directed narrative stories for 110 everyday-activity scenarios, with 20 texts per scenario. Separately, workers wrote 15 questions per scenario (3 temporal, 3 content, 3 reasoning, and 6 free questions) without seeing a specific text. Each text was paired with 15 randomly selected questions from its scenario. Five workers categorized each text–question pair as text-based, script-based, unknown, or unfitting; majority vote determined inclusion. For answerable pairs, workers supplied plausible correct and incorrect answers. The data were spellchecked, pronouns normalized, and invalid or instructional items filtered; final answers were selected and manually validated. |

## Q055

**Is it possible to convert a cloze-style questions to a naturally-looking questions?**

[Simple and Effective Semi-Supervised Question Answering](https://arxiv.org/pdf/1804.00720) · [arXiv](https://arxiv.org/abs/1804.00720)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q056

**How much does this model improve state-of-the-art?**

[Improving Implicit Discourse Relation Classification by Modeling Inter-dependencies of Discourse Units in a Paragraph](https://arxiv.org/pdf/1804.05918) · [arXiv](https://arxiv.org/abs/1804.05918)

- **Human reference 1** — the basic model yields good performance for recognizing explicit discourse relations as well, which is comparable with previous best result (92.05% macro F1-score and 93.09% accuracy as reported in BIBREF11 )., full paragraph-level neural network model achieves the best macro-average F1-score of 48.82% in predicting implicit discourse relations, which outperforms previous neural tensor network models (e.g., BIBREF18 ) by more than 2 percents and outperforms the best previous system BIBREF19 by 1 percent., Then we also created ensemble models by applying majority voting to combine results of ten runs. From table 5 , each ensemble model obtains performance improvements compared with single model. The full model achieves performance boosting of (51.84 - 48.82 = 3.02) and (94.17 - 93.21 = 0.96) in macro F1-scores for predicting implicit and explicit discourse relations respectively.
- **Human reference 2** — 1 percent

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 1 percentage point in macro-average F1 for implicit discourse relations, reaching 48.82%; more than 2 percentage points over previous neural tensor network models. | Unanswerable |
| 2000 | It outperforms previous neural tensor network models by more than 2 percentage points and the best previous system by 1 percentage point in implicit discourse-relation macro F1, achieving 48.82%. | Unanswerable |
| 4000 | 1 percentage point in implicit discourse-relation macro-average F1 (48.82%), and more than 2 percentage points over neural tensor network models. | It outperforms previous state-of-the-art systems on PDTB, but the amount of improvement is not specified. |

## Q057

**What metrics are used for evaluation?**

[Generating Descriptions from Structured Data Using a Bifocal Attention Mechanism and Gated Orthogonalization](https://arxiv.org/pdf/1804.07789) · [arXiv](https://arxiv.org/abs/1804.07789)

- **Human reference 1** — BLEU-4, NIST-4, ROUGE-4
- **Human reference 2** — BLEU-4, NIST-4, ROUGE-4

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | BLEU-4, NIST-4, and ROUGE-4. | BLEU-4, NIST-4, and ROUGE-4. |
| 2000 | BLEU-4, NIST-4, and ROUGE-4. | BLEU-4, NIST-4, and ROUGE-4. |
| 4000 | BLEU-4, NIST-4, and ROUGE-4. | BLEU-4, NIST-4, and ROUGE-4. |

## Q058

**Do they use pretrained embeddings?**

[Generating Descriptions from Structured Data Using a Bifocal Attention Mechanism and Gated Orthogonalization](https://arxiv.org/pdf/1804.07789) · [arXiv](https://arxiv.org/abs/1804.07789)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Unanswerable |
| 2000 | Yes | Unanswerable |
| 4000 | Yes | Yes |

## Q059

**What criteria are used to select the 8,640 English sentences?**

[Examining Gender and Race Bias in Two Hundred Sentiment Analysis Systems](https://arxiv.org/pdf/1805.04508) · [arXiv](https://arxiv.org/abs/1805.04508)

- **Human reference 1** — Sentences involving at least one race- or gender-associated word, sentence have to be short and grammatically simple, sentence have to include expressions of sentiment and emotion.
- **Human reference 2** — generated with the various combinations of INLINEFORM4 person INLINEFORM5 and INLINEFORM6 emotion word INLINEFORM7 values across the eleven templates, differ only in one word corresponding to gender or race

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Sentences are short, grammatically simple, and contain at least one race- or gender-associated word. They are generated from eleven author-designed templates: seven with emotion words and four neutral templates without emotion words. Person variables are instantiated with selected female/male and race-associated noun phrases, and emotion variables use words for anger, fear, joy, and sadness at varying intensities. | Unanswerable |
| 2000 | Sentences were generated from 11 short, grammatically simple templates containing at least one race- or gender-associated word. Templates 1–7 include emotion words (anger, fear, joy, or sadness); templates 8–11 are neutral and contain no emotion words. Person and emotion-word variables were instantiated with pre-chosen noun phrases and thesaurus-derived emotion words, and all generated sentences were manually checked for grammatical well-formedness. | The sentences are short, grammatically simple, and include at least one race- or gender-associated word. They are generated from 11 author-developed templates: templates 1–7 include emotion words to express emotions, and templates 8–11 contain no emotion words to provide neutral sentences. Template variables are instantiated with pre-chosen person noun phrases and emotion words. |
| 4000 | The sentences were generated from 11 short, grammatically simple templates containing at least one race- or gender-associated word. Templates 1–7 include emotion words—20 words representing anger, fear, joy, or sadness at varying intensities or describing emotional situations/events—while templates 8–11 are neutral and contain no emotion words. Person variables were instantiated with pre-chosen female/male and race-associated noun phrases and names. All generated sentences were manually checked for grammatical well-formedness. | The sentences are generated from 11 short, grammatically simple templates, each containing at least one race- or gender-associated person term. Templates 1–7 include emotion words (anger, fear, joy, or sadness); templates 8–11 are neutral and contain no emotion words. Person and emotion-word variables are instantiated with pre-chosen noun phrases, names, and emotion words, and the resulting sentences are manually checked for grammatical well-formedness. |

## Q060

**by how much did nus outperform abus?**

[Neural User Simulation for Corpus-based Policy Optimisation for Spoken Dialogue Systems](https://arxiv.org/pdf/1805.06966) · [arXiv](https://arxiv.org/abs/1805.06966)

- **Human reference 1** — Average success rate is higher by 2.6 percent points.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 3.4 percentage points in success rate and 0.5 in average reward (93.4% and 13.8 for NUS vs 90.0% and 13.3 for ABUS). | Unanswerable |
| 2000 | 3.4 percentage points in success rate (93.4% vs 90.0%) and 0.5 in average reward (13.8 vs 13.3) in human evaluation. | Unanswerable |
| 4000 | 3.4 percentage points in success rate (93.4% vs 90.0%) and 0.5 average reward (13.8 vs 13.3) in human evaluation. | NUS outperformed ABUS by 3.4 percentage points in best real-user success rate (93.4% vs. 90%). |

## Q061

**what was the baseline?**

[Combining Advanced Methods in Japanese-Vietnamese Neural Machine Translation](https://arxiv.org/pdf/1805.07133) · [arXiv](https://arxiv.org/abs/1805.07133)

- **Human reference 1** — traditional phrase-based statistical machine translation (SMT), NMT system
- **Human reference 2** — traditional phrase-based statistical machine translation (SMT), NMT system

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | KyTea-segmented Japanese texts and pyvi-segmented Vietnamese texts, with phrase-based SMT and NMT baseline systems in each translation direction. | KyTea-segmented Japanese texts and pyvi-segmented Vietnamese texts, with both phrase-based SMT and NMT systems built for each translation direction. |
| 2000 | KyTea-segmented Japanese texts and pyvi-segmented Vietnamese texts, with both phrase-based SMT and NMT baseline systems trained for each translation direction. | KyTea-segmented Japanese texts and pyvi-segmented Vietnamese texts, with both phrase-based SMT and NMT systems built for each translation direction. |
| 4000 | KyTea-segmented Japanese and pyvi-segmented Vietnamese training data, with phrase-based SMT and NMT baseline systems for each translation direction. | KyTea-segmented Japanese texts and pyvi-segmented Vietnamese texts, with phrase-based SMT and NMT baseline systems for each translation direction. |

## Q062

**Which dataset has been used in this work?**

[Text Classification based on Word Subspace with Term-Frequency](https://arxiv.org/pdf/1806.03125) · [arXiv](https://arxiv.org/abs/1806.03125)

- **Human reference 1** — Reuters-8 dataset without stop words
- **Human reference 2** — The Reuters-8 dataset (with stop words removed)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Reuters-8 database. | Reuters-8 dataset, a preprocessed format of Reuters-21578, without stop words. |
| 2000 | Reuters-8 database. | Reuters-8 dataset without stop words, a preprocessed format of Reuters-21578. |
| 4000 | Reuters-8 dataset, a preprocessed single-label classification format of Reuters-21578, without stop words. | Reuters-8 dataset, a preprocessed format of Reuters-21578, without stop words. |

## Q063

**Why are current ELS's not sufficiently effective?**

[Entity Commonsense Representation for Neural Abstractive Summarization](https://arxiv.org/pdf/1806.05504) · [arXiv](https://arxiv.org/abs/1806.05504)

- **Human reference 1** — Linked entities may be ambiguous or too common
- **Human reference 2** — linked entities extracted from ELS's have issues because of low precision rates BIBREF11 and design challenges in training datasets BIBREF12 . These issues can be summarized into two parts: ambiguity and coarseness., the linked entities may also be too common to be considered an entity.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They may introduce unresolved ambiguities and irrelevant entities, making extracted linked entities too ambiguous and coarse to be relevant to the summary. | They can introduce unresolved ambiguities and irrelevant, overly coarse entities due to low precision rates and training-data design challenges. |
| 2000 | They can introduce unresolved ambiguities and irrelevant entities due to low precision rates and training-data design challenges. Extracted entities may be ambiguous, erroneous, or too common and thus irrelevant to the summary. | They have low precision and training-data design challenges, causing linked entities to be ambiguous, incorrectly linked, irrelevant, or too common/coarse for summarization. |
| 4000 | They can introduce unresolved entity ambiguities and irrelevant or erroneous entities due to low precision and training-data design challenges. Entities may be ambiguous, overly common, incorrectly linked, or correctly linked but irrelevant to the summary. | They have low precision and training-data design challenges, causing ambiguous linked entities and coarse outputs that include incorrect or irrelevant entities. |

## Q064

**What experiments do they use to quantify the extent of interpretability?**

[Imparting Interpretability to Word Embeddings while Preserving Semantic Structure](https://arxiv.org/pdf/1807.07279) · [arXiv](https://arxiv.org/abs/1807.07279)

- **Human reference 1** — Human evaluation for interpretability using the word intrusion test and automated evaluation for interpretability using a semantic category-based approach based on the method and category dataset (SEMCAT).
- **Human reference 2** — semantic category-based approach

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They quantify interpretability using a semantic category-based evaluation based on SEMCAT, calculating an Interpretability Score (IS) for each embedding dimension in both positive and negative directions according to overlap between extreme-valued words and semantic categories. | Unanswerable |
| 2000 | They quantify interpretability using a semantic category-based approach based on SEMCAT, calculating an Interpretability Score from the overlap between category words and the highest- and lowest-valued words in each embedding dimension. | They quantify interpretability using a semantic category-based approach based on SEMCAT, applying a modified version that accounts for possible sub-groupings within categories. They calculate an Interpretability Score from the overlap between words with the highest and lowest values in each embedding dimension and SEMCAT category words, averaging scores across dimensions. |
| 4000 | They use a semantic category-based quantitative evaluation using the Interpretability Score (IS), a modified SEMCAT-based method that measures positive and negative dimension alignment with semantic categories. They also conduct qualitative evaluation of dimension-value distributions. | They quantify interpretability using a semantic category-based approach based on SEMCAT, applying a modified method that accounts for possible sub-groupings within categories. They calculate an Interpretability Score (IS) from the overlap between the highest- and lowest-valued words in each embedding dimension and SEMCAT category words. |

## Q065

**Where does the ancient Chinese dataset come from?**

[Ancient-Modern Chinese Translation with a Large Training Dataset](https://arxiv.org/pdf/1808.03738) · [arXiv](https://arxiv.org/abs/1808.03738)

- **Human reference 1** — ancient Chinese history records in several dynasties (about 1000BC-200BC) and articles written by celebrities of that era
- **Human reference 2** — Ancient Chinese history records in several dynasties and articles written by celebrities during 1000BC-200BC collected from the internet

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It was collected from 1.7K bilingual ancient-modern Chinese articles on the internet, mainly ancient Chinese history records from several dynasties (about 1000BC–200BC) and articles written by celebrities of that era. | It was collected from 1.7K bilingual ancient-modern Chinese articles on the internet, mainly ancient Chinese history records from several dynasties (about 1000BC–200BC) and articles written by celebrities of that era. |
| 2000 | It was collected from the internet, mainly from ancient Chinese history records across several dynasties (about 1000BC–200BC) and articles written by celebrities of that era. | 1.7K bilingual ancient-modern Chinese articles collected from the internet, largely from ancient Chinese historical records spanning several dynasties (about 1000 BC–200 BC) and articles written by celebrities of that era. |
| 4000 | It was collected from 1.7K bilingual ancient–modern Chinese articles on the internet, largely from ancient Chinese history records from several dynasties (about 1000BC–200BC) and articles written by celebrities of that era. | It was collected from 1.7K bilingual ancient-modern Chinese articles on the internet, largely from ancient Chinese historical records from several dynasties (about 1000BC–200BC) and articles written by celebrities of that era. |

## Q066

**what data did they use?**

[Pyramidal Recurrent Unit for Language Modeling](https://arxiv.org/pdf/1808.09029) · [arXiv](https://arxiv.org/abs/1808.09029)

- **Human reference 1** — Penn Treebank, WikiText2
- **Human reference 2** — Penn Treebank (PTB) , WikiText2 (WT-2)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Penn Treebank (PTB) and WikiText-2 (WT-2) datasets for word-level language modeling. | Penn Treebank (PTB) and WikiText-2 (WT-2), using the same training, validation, and test splits as AWD-LSTM. |
| 2000 | Penn Treebank (PTB) and WikiText-2 (WT-2) datasets. | Penn Treebank (PTB) and WikiText-2 (WT-2), using the same training, validation, and test splits as AWD-LSTM. |
| 4000 | Penn Treebank (PTB) and WikiText-2 (WT-2) datasets for word-level language modeling, using the same training, validation, and test splits as AWD-LSTM. | Penn Treebank (PTB) and WikiText-2 (WT-2), using the same training, validation, and test splits as AWD-LSTM. |

## Q067

**What is the invertibility condition?**

[Unsupervised Learning of Syntactic Structure with Invertible Neural Projections](https://arxiv.org/pdf/1808.09111) · [arXiv](https://arxiv.org/abs/1808.09111)

- **Human reference 1** — The neural projector must be invertible.
- **Human reference 2** — we constrain our neural projector with two requirements: (1) INLINEFORM0 and (2) INLINEFORM1 exists

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The neural projector must be one-to-one and have an inverse. | The neural projector must be invertible: it must be one-to-one, and its inverse must exist. |
| 2000 | The neural projector must be one-to-one and have an inverse; equivalently, its Jacobian determinant must be nonzero and differentiable. | The neural projector must be one-to-one, and its inverse must exist. |
| 4000 | The neural projector must be one-to-one and have an inverse; equivalently, its Jacobian determinant must be nonzero. | The neural projector must be bijective and have an existing inverse; its Jacobian determinant must be nonzero and differentiable. |

## Q068

**What are the baseline methods?**

[Adaptive Semi-supervised Learning for Cross-domain Sentiment Classification](https://arxiv.org/pdf/1809.00530) · [arXiv](https://arxiv.org/abs/1809.00530)

- **Human reference 1** — (1) Naive, (2) mSDA BIBREF7, (3) NaiveNN, (4) AuxNN BIBREF4, (5) ADAN BIBREF16, (6) MMD
- **Human reference 2** — non-domain-adaptive baseline with bag-of-words representations and SVM classifier, mSDA, non-domain-adaptive CNN trained on source domain, neural model that exploits auxiliary tasks, adversarial training to reduce representation difference between domains, variants of deep CNNs are used for encoding images and the MMDs of multiple layers are jointly minimized

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | NaiveNN, FANN, and other baseline methods (baseline 1–6). | NaiveNN and FANN. |
| 2000 | Naive, mSDA, NaiveNN, AuxNN, ADAN, and MMD. | NaiveNN, FANN, structural correspondence learning (SCL), maximum mean discrepancy (MMD), and adversarial training. |
| 4000 | Naive, mSDA, NaiveNN, AuxNN, ADAN, and MMD. | Naive, mSDA, NaiveNN, AuxNN, ADAN, and MMD. |

## Q069

**What are the sources of the datasets?**

[Multilingual Clustering of Streaming News](https://arxiv.org/pdf/1809.00540) · [arXiv](https://arxiv.org/abs/1809.00540)

- **Human reference 1** — rupnik2016news
- **Human reference 2** — rupnik2016news, Deutsche Welle's news website

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A dataset adapted from Rupnik et al. (2016), and a larger corpus collected from Deutsche Welle’s news website. | The IDF corpus was collected from Deutsche Welle’s news website. The evaluation dataset was adapted from a dataset originally constructed for binary classification of joining cluster pairs. |
| 2000 | The clustering development and evaluation datasets were constructed from the dataset in Rupnik et al. (2016). IDF scores used a larger dataset collected from Deutsche Welle’s news website. | The development and evaluation datasets were constructed from the dataset in Rupnik et al. (2016). IDF scores used a larger dataset collected from Deutsche Welle’s news website. |
| 4000 | The labeled development and evaluation datasets were adapted from the cluster-pair classification dataset of Rupnik et al. (2016). A separate larger dataset for IDF computation was collected from Deutsche Welle’s news website. | The evaluation datasets were constructed from the Rupnik et al. (2016) dataset. IDF scores used a larger dataset collected from Deutsche Welle’s news website. |

## Q070

**What types of social media did they consider?**

[Causal Explanation Analysis on Social Media](https://arxiv.org/pdf/1809.01202) · [arXiv](https://arxiv.org/abs/1809.01202)

- **Human reference 1** — Facebook status update messages
- **Human reference 2** — Facebook status update messages

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Facebook status update messages and tweets. | Facebook social media posts. |
| 2000 | Facebook status update messages and tweets. | Facebook and tweets/social media text. |
| 4000 | Facebook status update messages, tweets, and Yelp reviews. | Facebook, tweets/Twitter, and Yelp reviews. |

## Q071

**Which datasets were used?**

[Cell-aware Stacked LSTMs for Modeling Sentences](https://arxiv.org/pdf/1809.02279) · [arXiv](https://arxiv.org/abs/1809.02279)

- **Human reference 1** — SNLI BIBREF22 and MultiNLI BIBREF23, Quora Question Pairs dataset BIBREF24, Stanford Sentiment Treebank (SST) BIBREF25
- **Human reference 2** — SNLI BIBREF22 and MultiNLI BIBREF23 datasets, Quora Question Pairs dataset BIBREF24, Stanford Sentiment Treebank (SST) BIBREF25

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | SNLI, MultiNLI, Quora Question Pairs, and the Stanford Sentiment Treebank (SST-2 and SST-5). | SNLI, MultiNLI, Quora Question Pairs, and SST. |
| 2000 | SNLI, MultiNLI, Quora Question Pairs, and Stanford Sentiment Treebank (SST; SST-2 and SST-5). | SNLI, MultiNLI, Quora Question Pairs, and SST. |
| 4000 | SNLI, MultiNLI, Quora Question Pairs, and the Stanford Sentiment Treebank (SST). | SNLI, MultiNLI, Quora Question Pairs, and the Stanford Sentiment Treebank (SST; SST-2 and SST-5). |

## Q072

**What were the baselines?**

[Cell-aware Stacked LSTMs for Modeling Sentences](https://arxiv.org/pdf/1809.02279) · [arXiv](https://arxiv.org/abs/1809.02279)

- **Human reference 1** — (i) models that use plain stacked LSTMs, (ii) models with different INLINEFORM0, (iii) models without INLINEFORM1, (iv) models that integrate lower contexts via peephole connections

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Plain stacked LSTMs and variants with different gate choices, without the additional gate, or with peephole connections integrating lower contexts. | Conventional stacked LSTMs. |
| 2000 | Plain stacked LSTMs; models with different vertical forget-gate settings; models without vertical forget gates; and models integrating lower contexts via peephole connections. | Conventional stacked LSTMs. |
| 4000 | Plain stacked LSTMs and a baseline CAS-LSTM using the best-performing SNLI configuration. | Conventional stacked LSTMs; models without the additional vertical forget gate using unweighted summation of two cell states; and constant versus trainable vertical forget-gate bias. |

## Q073

**Do the authors hypothesize that humans' robustness to noise is due to their general knowledge?**

[Explicit Utilization of General Knowledge in Machine Reading Comprehension](https://arxiv.org/pdf/1809.03449) · [arXiv](https://arxiv.org/abs/1809.03449)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Yes |
| 2000 | Yes | Unanswerable |
| 4000 | Yes | Yes |

## Q074

**What type of model is KAR?**

[Explicit Utilization of General Knowledge in Machine Reading Comprehension](https://arxiv.org/pdf/1809.03449) · [arXiv](https://arxiv.org/abs/1809.03449)

- **Human reference 1** — Lexicon Embedding Layer, Context Embedding Layer, Coarse Memory Layer, Refined Memory Layer, Answer Span Prediction Layer

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Machine reading comprehension model. | Machine Reading Comprehension model. |
| 2000 | An end-to-end machine reading comprehension model (Knowledge Aided Reader). | Knowledge Aided Reader, an end-to-end machine reading comprehension model. |
| 4000 | An end-to-end machine reading comprehension model. | An end-to-end machine reading comprehension model (Knowledge Aided Reader). |

## Q075

**Where is a question generation model used?**

[Knowledge Based Machine Reading Comprehension](https://arxiv.org/pdf/1809.04267) · [arXiv](https://arxiv.org/abs/1809.04267)

- **Human reference 1** — The question generation model provides each candidate answer with a score by measuring semantic relevance between the question and the generated question based on the semantics of the candidate answer.
- **Human reference 2** — framework consisting of both a question answering model and a question generation model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It is used to generate a question from the path between an anchor and a candidate answer, and to score each candidate answer by measuring semantic relevance between the original question and the generated question. | It generates a question based on the semantics of a candidate answer, using the path between an anchor and the candidate answer. |
| 2000 | It is used to generate a question from the path between an anchor and a candidate answer, then measure semantic relevance between the generated question and the original question to score the candidate answer. | It generates a question based on the semantics of a candidate answer. |
| 4000 | It generates a question from the semantics of a candidate answer and is used with a paraphrasing model to measure relevance between the generated and original questions for answer ranking. | It generates a question from the semantics of a candidate answer, which is compared with the original question by a paraphrasing model for answer ranking. |

## Q076

**what is the size of the real-world civil case dataset?**

[Automatic Judgment Prediction via Legal Reading Comprehension](https://arxiv.org/pdf/1809.06537) · [arXiv](https://arxiv.org/abs/1809.06537)

- **Human reference 1** — 100 000 documents
- **Human reference 2** — INLINEFORM1 cases

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q077

**what evaluation metrics are reported?**

[Automatic Judgment Prediction via Legal Reading Comprehension](https://arxiv.org/pdf/1809.06537) · [arXiv](https://arxiv.org/abs/1809.06537)

- **Human reference 1** — precision, recall, F1 and accuracy
- **Human reference 2** — precision, recall, F1 , accuracy

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Precision, recall, F1 score for positive samples, and accuracy (Acc). | Precision, recall, F1, and accuracy. |
| 2000 | Precision, recall, F1 score (for positive samples, mean over 10 experiments), and accuracy (proportion of correctly classified test samples; equal to micro-precision). | Precision, recall, F1, and accuracy. |
| 4000 | Precision, recall, F1 score (for positive samples, averaged over 10 experiments), and accuracy (the proportion of correctly classified test samples, equal to micro-precision). | Precision, recall, F1, and accuracy. |

## Q078

**Do they use datasets with transcribed text or do they determine text from the audio?**

[Multimodal Speech Emotion Recognition Using Audio and Text](https://arxiv.org/pdf/1810.04635) · [arXiv](https://arxiv.org/abs/1810.04635)

- **Human reference 1** — They use text transcription.
- **Human reference 2** — both

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They determine text from the audio using ASR; “-ASR” models use transcripts processed by the Google Cloud Speech API. | They determine text from the audio using automatic speech recognition; the extracted speech transcripts are then tokenized and used as textual input. |
| 2000 | They determine text from the audio: speech transcripts are extracted using ASR technologies, with processed transcripts from the Google Cloud Speech API used for “-ASR” models. | They use speech transcripts as text input and also evaluate ASR-processed transcripts extracted from audio (5.53% WER). |
| 4000 | They use both: released IEMOCAP transcripts and transcripts generated from the audio using the Google Cloud Speech API. | They use both: released IEMOCAP transcripts and transcripts determined from the audio using the Google Cloud Speech API (5.53% WER). |

## Q079

**By how much does their model outperform the state of the art results?**

[Multimodal Speech Emotion Recognition Using Audio and Text](https://arxiv.org/pdf/1810.04635) · [arXiv](https://arxiv.org/abs/1810.04635)

- **Human reference 1** — the attention model, MDREA, also outperforms the best existing research results (WAP 0.690 to 0.688)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 0.3 percentage points (WAP 0.691 vs. 0.688). | 0.028 WAP (0.718 vs. 0.690). |
| 2000 | 3.0 percentage points (68.8% to 71.8%). | 0.2 to 3.0 percentage points (68.8% to 71.8% versus 68.8%). |
| 4000 | 2.8 percentage points (from 68.8% to 71.8%). | 2.8 percentage points (71.8% versus 69.0%). |

## Q080

**What does the TextWorld ACG dataset contain?**

[Generating Diverse Numbers of Diverse Keyphrases](https://arxiv.org/pdf/1810.05241) · [arXiv](https://arxiv.org/abs/1810.05241)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | TextWorld ACG contains example observations and admissible commands. | Example observations and admissible commands. |
| 2000 | Example observations and admissible commands. | Example observations and admissible commands. |
| 4000 | Example observations and admissible commands. | Example observations and admissible commands. |

## Q081

**what are the existing approaches?**

[Embedding Geographic Locations for Modelling the Natural Environment using Flickr Tags and Structured Data](https://arxiv.org/pdf/1810.12091) · [arXiv](https://arxiv.org/abs/1810.12091)

- **Human reference 1** — BOW-Tags, BOW-KL(Tags), BOW-All, GloVe

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Existing approaches include learning word embeddings from geographic co-use of words; learning POI embeddings from sequences of user POI visits using Skip-gram, pairwise ranking losses, temporal embeddings, geographic context and hierarchical preference ranking; and training CBOW models on spatially ordered POIs to derive POI-type and zone vectors for land-use prediction. | Existing approaches include bag-of-words representations derived from Flickr tags; manual evaluation of image content by ecologists; modelling urban regions; identifying points of interest and itineraries; and off-the-shelf GloVe word embeddings. |
| 2000 | Existing approaches include: - Learning low-dimensional city-neighbourhood representations from census data using principal component analysis and stacked autoencoders. - Learning word embeddings using geographic coordinates, based on words used in the same locations. - Learning POI embeddings from sequences of user visits using Skip-gram or CBOW; extensions incorporate visit frequency, temporal embeddings, geographic context, distances, and pairwise preference-ranking losses. - Learning POI-type vectors from spatially ordered POIs within traffic-based urban zones, then averaging POI vectors to represent zones for land-use prediction. - Learning representations from structured data such as knowledge graphs, social networks, and taxonomies. - Combining word embedding models with structured information, including knowledge graphs, semantic categories, sentiment lexicons, and antonymy lexicons. | Existing approaches include: - Bag-of-words representations derived from Flickr tags for predicting environmental phenomena. - Manual evaluation of social-media image content by ecologists. - Principal component analysis and stacked autoencoders to represent city neighbourhoods from census data. - Word embeddings learned using geographic co-occurrence of words. - Skip-gram, CBOW, temporal, geographically hierarchical pairwise-ranking, and graph-based embedding methods for POIs, visits, spatio-temporal hotspots, and urban activities. - Structured environmental information represented through numerical features and categorical datasets. |
| 4000 | Existing approaches include: - Learning low-dimensional neighbourhood representations from census data using principal component analysis and stacked autoencoders. - Learning word embeddings using geographic coordinates, based on words used in the same locations. - Learning POI embeddings from sequences of user visits using Skip-gram or CBOW, sometimes with pairwise ranking, temporal embeddings, geographic context, or spatial ordering. - Learning spatio-temporal hotspot embeddings from social-media location, time and text data, including graph-based embeddings. - Representing POI types with Skip-gram based on nearby POI types. - Encoding locations by combining a bag-of-words representation of geographically nearby Flickr tags with structured scientific-data features. | Existing approaches include: - Bag-of-words representations of geographically nearby Flickr tags, concatenated with structured scientific-data features. - Low-dimensional neighbourhood representations learned from census data using principal component analysis and stacked autoencoders. - Word embeddings learned using geographic co-location of words. - POI embeddings based on sequences of user visits, using Skip-gram, CBOW, pairwise-ranking losses, temporal embeddings, and geographic context. - Zone representations formed by averaging POI vectors to predict land-use types. - Spatio-temporal hotspot embeddings from social-media location, time, and text, including neighborhood averaging and graph-based methods. - Skip-gram representations of POI types based on nearby POI types. - Flickr-tag word embeddings aimed at capturing word meaning. |

## Q082

**Where are the hotel reviews from?**

[ReviewQA: a relational aspect-based opinion reading dataset](https://arxiv.org/pdf/1810.12196) · [arXiv](https://arxiv.org/abs/1810.12196)

- **Human reference 1** — TripAdvisor
- **Human reference 2** — TripAdvisor

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | TripAdvisor | Unanswerable |
| 2000 | TripAdvisor website. | TripAdvisor website |
| 4000 | TripAdvisor website. | TripAdvisor website |

## Q083

**Is fine-tuning required to incorporate these embeddings into existing models?**

[DOLORES: Deep Contextualized Knowledge Graph Embeddings](https://arxiv.org/pdf/1811.00147) · [arXiv](https://arxiv.org/abs/1811.00147)

- **Human reference 1** — No
- **Human reference 2** — No

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | No | No |
| 2000 | No | No |
| 4000 | No | No |

## Q084

**How are meaningful chains in the graph selected?**

[DOLORES: Deep Contextualized Knowledge Graph Embeddings](https://arxiv.org/pdf/1811.00147) · [arXiv](https://arxiv.org/abs/1811.00147)

- **Human reference 1** — No
- **Human reference 2** — utilize the machinery of language modeling using deep neural networks to learn Dolores embeddings.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Meaningful entity-relation chains are generated by performing several node2vec-style second-order random walks on the knowledge graph, with parameters p and q controlling revisiting likelihood and breadth-first versus depth-first bias. | Meaningful entity-relation chains are generated by 2nd-order random walks using node2vec’s path-generation component. Parameters p and q control the bias toward revisiting nodes and breadth-first versus depth-first exploration. |
| 2000 | Meaningful entity-relation chains are generated by performing several node2vec-style second-order random walks on the knowledge graph. The parameters p and q control the likelihood of revisiting nodes and the breadth-first versus depth-first bias. | Meaningful entity-relation chains are generated by 2nd-order random walks using node2vec’s path-generation component. Parameters p and q control revisiting nodes and bias walks toward breadth-first or depth-first sampling. |
| 4000 | Meaningful entity-relation chains are generated by performing several node2vec-style second-order random walks on the knowledge graph. The parameters p and q control immediate revisiting and breadth-first versus depth-first bias, respectively. | Meaningful entity-relation chains are generated by 2nd-order node2vec random walks. The parameters p and q control the likelihood of revisiting a node and the breadth-first versus depth-first bias, respectively. |

## Q085

**Which text embedding methodologies are used?**

[From Free Text to Clusters of Content in Health Records: An Unsupervised Graph Partitioning Approach](https://arxiv.org/pdf/1811.05711) · [arXiv](https://arxiv.org/abs/1811.05711)

- **Human reference 1** — Document to Vector (Doc2Vec)
- **Human reference 2** — Doc2Vec, PV-DBOW model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | PV-DBOW Doc2Vec text embeddings, trained with negative sampling. | Bag-of-words TF–IDF representations and Paragraph Vectors/Doc2Vec using Distributed Bag of Words (PV-DBOW). |
| 2000 | PV-DBOW Doc2Vec (Paragraph Vectors), trained using Gensim. | PV-DBOW Doc2Vec (Paragraph Vectors) text embeddings, implemented with Gensim. |
| 4000 | Paragraph Vectors/Doc2Vec using the Distributed Bag of Words (PV-DBOW) training method. | PV-DBOW Doc2Vec (paragraph vectors), trained using the Gensim Python library. |

## Q086

**How effective is their NCEL approach overall?**

[Neural Collective Entity Linking](https://arxiv.org/pdf/1811.08603) · [arXiv](https://arxiv.org/abs/1811.08603)

- **Human reference 1** — NCEL consistently outperforms various baselines with a favorable generalization ability

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | NCEL outperforms all baseline methods on both easy and hard cases, with particularly greater gains from global information on hard datasets. It is robust and generalizes well to difficult entity linking; attention and embedding features provide notable robustness to noise on WW. | NCEL is reported to achieve state-of-the-art performance on six benchmark datasets while being efficiently trainable end-to-end. It combines local contextual attention with GCN-based collective disambiguation, and reduces global computation through a sliding-window subgraph approach. |
| 2000 | NCEL outperforms all baseline methods on five public benchmarks, including both easy and hard cases, and is reported to outperform state-of-the-art collective methods across the datasets. Its global module is especially helpful on difficult cases, while attention and embedding features provide non-negligible robustness gains on the noisy WW dataset. | NCEL consistently outperforms various baselines across five public benchmarks and outperforms all baseline methods on both the easy TAC2010 and hard WW datasets. Its global component provides greater improvements on the harder WW dataset, where local features are less sufficient, indicating robustness and favorable generalization to difficult entity linking. |
| 4000 | NCEL consistently outperforms baseline methods, achieves the best performance in most GERBIL cases, and shows good generalization across five datasets. It is particularly helpful on hard entity-linking cases where global information is needed, and is robust to noisy data through attention and embedding features. | NCEL consistently outperforms the evaluated baselines across five public benchmarks, including both easy (TAC2010) and hard (WW) settings, indicating favorable generalization. Its global module provides larger gains on the hard WW dataset, while attention and embedding features have non-negligible benefits there by improving robustness to noise and semantic accuracy. |

## Q087

**What kind of model do they use?**

[A Joint Model for Multimodal Document Quality Assessment](https://arxiv.org/pdf/1901.01010) · [arXiv](https://arxiv.org/abs/1901.01010)

- **Human reference 1** — visual model is based on fine-tuning an Inception V3 model BIBREF1 over visual renderings of documents, while our textual model is based on a hierarchical biLSTM. We further combine the two into a joint model. , neural network models
- **Human reference 2** — Inception V3, biLSTM

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They use a biLSTM text model, an ImageNet-pretrained Inception image model, and a Joint model that concatenates the 512-dimensional biLSTM representation with the 2,048-dimensional Inception representation. | A joint multimodal classification model integrating visual features from Inception V3 and textual features from a biLSTM, combined through a feed-forward layer and softmax. |
| 2000 | A joint model integrating visual features learned through Inception V3 with textual features learned through a biLSTM. | A joint multimodal classification model combining visual document embeddings from pretrained Inception V3 with textual embeddings from a biLSTM, followed by a feed-forward layer and softmax. |
| 4000 | A joint classification model integrating visual features from ImageNet-pretrained Inception V3 and textual features from a bidirectional LSTM, combined through a feed-forward layer and softmax. | A joint document-quality classification model combining visual embeddings from fine-tuned Inception V3 screenshots with textual embeddings from a hierarchical biLSTM, followed by a feed-forward layer and softmax. |

## Q088

**Which is more useful, visual or textual features?**

[A Joint Model for Multimodal Document Quality Assessment](https://arxiv.org/pdf/1901.01010) · [arXiv](https://arxiv.org/abs/1901.01010)

- **Human reference 1** — It depends on the dataset. Experimental results over two datasets reveal that textual and visual features are complementary.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Neither universally: visual features perform comparably to text features, while combining visual and textual features is most useful and achieves the best results in most datasets. | Neither is universally more useful: on arXiv they are similarly discriminative overall; biLSTM is higher by 1.8% on cs.lg, Inception is higher by 1.3% on cs.ai, and they are indistinguishable on cs.cl. Combining visual and textual features is generally most useful. |
| 2000 | Visual and textual features are complementary. Visual features were comparable to textual features overall; visual features outperformed text on Wikipedia and arXiv cs.ai, while text outperformed visual on arXiv cs.lg. Their joint use achieved the best results on Wikipedia, cs.ai, and cs.cl. | Neither is uniformly more useful: visual and textual features have similar discriminative performance overall and are complementary; their combination generally achieves the best results. |
| 4000 | Neither is uniformly more useful: visual features outperformed textual features on Wikipedia and arXiv cs.ai, textual features outperformed visual features on arXiv cs.lg, and they were indistinguishable on cs.cl. Combined visual and textual features were generally best. | Neither is uniformly more useful: visual and textual features have comparable discriminative performance overall, with differences by dataset. Their combination is more useful, as the joint model achieves the best results on Wikipedia and two arXiv subsets. |

## Q089

**What machine learning and deep learning methods are used for RQE?**

[A Question-Entailment Approach to Question Answering](https://arxiv.org/pdf/1901.08079) · [arXiv](https://arxiv.org/abs/1901.08079)

- **Human reference 1** — Logistic Regression, neural networks

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Machine learning: supervised Logistic Regression, including a hybrid with an IR baseline for question similarity detection. Deep learning: CNN-based distributed vector representations; recurrent and convolutional gated-convolution models pre-trained in an encoder-decoder framework; and a DL model using GloVe word embeddings. Neural-network embeddings mentioned include siamese networks, Bi-LSTM, GRU, and CNNs. | Logistic regression classifier and a deep learning model. |
| 2000 | Machine learning: feature-based Logistic Regression classifier for question-pair entailment/no-entailment, combined with IR for candidate retrieval and ranking. Deep learning: an RNN-based sentence-embedding model with pretrained 300-dimensional GloVe embeddings and a softmax classifier. The paper also references CNN-based distributed representations, recurrent-convolutional gated convolution models, and neural embeddings from siamese networks, Bi-LSTMs, GRUs, and CNNs. | Logistic Regression classifier and a deep learning neural network adapted from Bowman et al., with three 600-dimensional ReLU layers, summed RNN word embeddings, pretrained 300-dimensional GloVe embeddings, and a softmax classifier. |
| 4000 | Logistic Regression and a deep learning sentence-embedding model using RNN embeddings initialized with pretrained GloVe vectors and a softmax classifier. | Machine learning: Logistic Regression classifier. Deep learning: a neural network adapted from Bowman et al., with three 600-dimensional ReLU layers, sentence representations formed by summing RNN word embeddings, pretrained 300-dimensional GloVe vectors, and a softmax classifier. |

## Q090

**Why masking words in the decoder is helpful?**

[Pretraining-Based Natural Language Generation for Text Summarization](https://arxiv.org/pdf/1902.09243) · [arXiv](https://arxiv.org/abs/1902.09243)

- **Human reference 1** — ecause this process is similar to the cloze task in BERT's pre-train process, therefore by using the ability of the contextual language model the decoder can generate more fluent and natural sequences.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Masking allows the refine decoder to predict one word using the source document and all other summary words, providing a more complete context consistent with BERT’s cloze-style pre-training. This lets it use contextual language-model abilities to generate more fluent and natural sequences. | Masking future words is helpful because a left-to-right decoder otherwise uses only preceding context; complete context includes both preceding and following tokens. Providing bidirectional context can reduce unnatural sequences, particularly repeated phrases. |
| 2000 | Masking each draft word lets the refine decoder predict it using both the source document and all other summary words, including following context. This provides a more complete input sequence consistent with BERT’s cloze-style pretraining, enabling use of contextual representations to generate more fluent and natural sequences. | Masking one word at a time lets the refine decoder use BERT’s contextualized representations from the other summary words and the source document. This provides more complete, bidirectional context consistent with BERT pre-training and resembles BERT’s cloze task, helping generate more fluent and natural sequences. |
| 4000 | Masking each draft word lets the refine decoder predict it using both preceding and following summary context plus the source document. This more complete context matches BERT’s cloze-style pretraining, enabling use of its contextual language-modeling ability to generate more fluent, natural sequences and mitigate limitations of left-context-only decoding. | Masking each draft word lets BERT encode the surrounding complete bidirectional context, consistent with its cloze-style pretraining. The refine decoder can then predict each word using the source document and both preceding and following summary words, producing more fluent and natural sequences. |

## Q091

**What labels do they create on their dataset?**

[Fast Prototyping a Dialogue Comprehension System for Nurse-Patient Conversations on Symptom Monitoring](https://arxiv.org/pdf/1903.03530) · [arXiv](https://arxiv.org/abs/1903.03530)

- **Human reference 1** — (1) the time the patient has been experiencing the symptom, (2) activities that trigger the symptom (to occur or worsen), (3) the extent of seriousness, (4) the frequency occurrence of the symptom, and (5) the location of symptom, No Answer
- **Human reference 2** — the time the patient has been experiencing the symptom, activities that trigger the symptom, the extent of seriousness, the frequency occurrence of the symptom, the location of symptom, 9 symptoms

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They label each answer by symptom and five clinical attributes: time experienced, triggering activities, seriousness/extent, frequency, and location. If the queried symptom or attribute is absent, the label is “No Answer.” | Conversation topics and clinical symptoms, including 11 topics and 9 symptoms. |
| 2000 | For each symptom–attribute query, they label the extracted answer from the dialogue. The five attribute labels are: time experienced, triggering activities, extent/seriousness, frequency, and location. If the queried symptom or attribute is absent, the label is “No Answer.” | Conversation topics, clinical symptoms, and symptom-attribute QA labels. For each multi-turn dialogue, a query specifies a symptom and attribute; the ground-truth answer is automatically labeled from template rules and manually verified. Unmentioned symptoms are labeled “No Answer.” |
| 4000 | Conversation topics, clinical symptoms, and answer entities for symptom attributes: time experienced, triggering activities, seriousness/extent, frequency, and location. Unmentioned queried symptoms or attributes are labeled “No Answer.” | For each multi-turn dialogue, they label a QA sample with a query specifying a symptom and attribute, and the ground-truth answer span. The five attribute types are symptom duration, triggering activities, seriousness/extent, frequency, and location. If the queried symptom or attribute is not mentioned, the label is “No Answer.” |

## Q092

**What error types is their model more reliable for?**

[Grammatical Error Correction and Style Transfer via Zero-shot Monolingual Translation](https://arxiv.org/pdf/1903.11283) · [arXiv](https://arxiv.org/abs/1903.11283)

- **Human reference 1** — grammatical, spelling and word order errors
- **Human reference 2** — spelling, word order and grammatical errors

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Punctuation, word order mistakes, and grammatical errors. It also fixes simple typos involving a missing or extra letter. | Punctuation, word-order mistakes, and grammatical errors. It also corrected word-order errors acceptably in 79% of Estonian cases. |
| 2000 | Punctuation, word-order mistakes, grammatical errors, and simple typos involving a missing or extra letter. | Grammatical, spelling, and word-order errors; it is less reliable for lexical/word-choice errors. |
| 4000 | Grammatical, spelling, and word-order errors; it handles punctuation and word-order mistakes well. It has more mixed performance on lexical/word-choice errors. | Grammatical, spelling, and word-order errors; it has more mixed performance on lexical/word-choice errors. |

## Q093

**what dataset is used?**

[Using Monolingual Data in Neural Machine Translation: a Systematic Study](https://arxiv.org/pdf/1903.11437) · [arXiv](https://arxiv.org/abs/1903.11437)

- **Human reference 1** — Europarl corpus , WMT newstest 2014, News-Commentary-11, Wikipedia from WMT 2014, Multi-UN, EU-Bookshop, Rapid, Common-Crawl (WMT 2017)
- **Human reference 2** — Europarl tests from 2006, 2007, 2008; WMT newstest 2014.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Europarl corpus, using its target side as in-domain monolingual training data for English–German and English–French. Evaluation uses Europarl test sets from 2007 and 2008, with 2006 for development; out-of-domain evaluation uses WMT newstest 2014. | Unanswerable |
| 2000 | Europarl corpus for in-domain training and Europarl 2007/2008 tests for evaluation; WMT newstest 2014 for out-of-domain evaluation. | Europarl is used as the in-domain dataset, with Europarl 2007 and 2008 test sets for evaluation and Europarl 2006 for development. Out-of-domain parallel data comprises 4 million sentences from News-Commentary-11, Wikipedia, Multi-UN, EU-Bookshop, Rapid, and Common-Crawl, depending on the language pair. |
| 4000 | Europarl corpus for in-domain training and evaluation (Europarl 2006 development; 2007 and 2008 tests); WMT newstest 2014 for out-of-domain evaluation. Baseline parallel data use WMT sources including News-Commentary-11, Wikipedia, Multi-UN, EU-Bookshop, Rapid and Common-Crawl. | Europarl is used as the in-domain dataset, with Europarl 2007 and 2008 test sets for evaluation and Europarl 2006 for development. Out-of-domain parallel training uses 4 million sentence pairs from WMT resources, including News-Commentary-11, Wikipedia, Multi-UN, EU-Bookshop, Rapid, and Common-Crawl depending on the language pair. |

## Q094

**Is an instance a sentence or an IE tuple?**

[Predicting Annotation Difficulty to Improve Task Routing and Model Performance for Biomedical Information Extraction](https://arxiv.org/pdf/1905.07791) · [arXiv](https://arxiv.org/abs/1905.07791)

- **Human reference 1** — sentence

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Sentence | A sentence. |
| 2000 | Sentence | Sentence. |
| 4000 | A sentence. | A sentence. |

## Q095

**What aspects of discussion are relevant to instructor intervention, according to the attention mechanism?**

[When to reply? Context Sensitive Models to Predict Instructor Interventions in MOOC Forums](https://arxiv.org/pdf/1905.10851) · [arXiv](https://arxiv.org/abs/1905.10851)

- **Human reference 1** — context inference

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The attention mechanism identifies specific posts or sequences of posts in a thread as relevant context, with the most recent post often serving as the query for determining which preceding discussion content prompts instructor intervention. | The attention mechanism models the relevant context as a contiguous sequence of posts from the original post, using recent posts—especially the ultimate or penultimate post—as queries to attend to prior thread contexts that may have triggered the instructor’s reply. |
| 2000 | Specific posts or contiguous sequences of posts that trigger a reply, particularly the most recent post and the preceding thread context that influence the intervention decision. | The attention mechanism treats the relevant discussion context as a linear, contiguous sequence of posts starting from the original post. Depending on the model, it attends to context using the most recent post, the penultimate post, or any previous post as the query. |
| 4000 | Specific posts or contiguous sequences of posts that propagate through the thread and serve as the latent context triggering an intervention; the most recent post or any prior post may act as the attention query. | The attention mechanism identifies the latent context: the contiguous sequence of prior posts most plausibly motivating intervention. It attends to post content and thread sequence/structure, using surrogate queries from the ultimate post, penultimate post, or any prior post to select relevant preceding context. |

## Q096

**Do they report results only on English data?**

[When to reply? Context Sensitive Models to Predict Instructor Interventions in MOOC Forums](https://arxiv.org/pdf/1905.10851) · [arXiv](https://arxiv.org/abs/1905.10851)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q097

**What is a semicharacter architecture?**

[Combating Adversarial Misspellings with Robust Word Recognition](https://arxiv.org/pdf/1905.11268) · [arXiv](https://arxiv.org/abs/1905.11268)

- **Human reference 1** — A semi-character based RNN (ScRNN) treats the first and last characters individually, and is agnostic to the ordering of the internal characters
- **Human reference 2** — processes a sentence of words with misspelled characters, predicting the correct words at each step

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A word representation that concatenates one-hot vectors for the first and last characters with a bag-of-characters representation of the internal characters. | Unanswerable |
| 2000 | A semi-character architecture represents each word by concatenating one-hot vectors of its first and last characters with a bag-of-characters representation of its internal characters, and processes the word sequence with an RNN to predict the correct words. | A word-recognition architecture based on an RNN that is designed to recognize words corrupted by character edits such as additions, deletions, swaps, and keyboard mistakes. |
| 4000 | A semi-character architecture represents each word by its first character, last character, and a bag-of-characters representation of its internal characters, then processes the word sequence with a BiLSTM to predict the correct words. It preserves the first and last characters individually but is agnostic to the order of internal characters. | A word representation that concatenates one-hot vectors for the first and last characters with a bag-of-characters representation of the internal characters; these representations are processed by a BiLSTM to predict the correct word at each sequence position. |

## Q098

**Is the G-BERT model useful beyond the task considered?**

[Pre-training of Graph Augmented Transformers for Medication Recommendation](https://arxiv.org/pdf/1906.00346) · [arXiv](https://arxiv.org/abs/1906.00346)

- **Human reference 1** — There is nothing specific about the approach that depends on medical recommendations. The approach combines graph data and text data into a single embedding.
- **Human reference 2** — It learns a representation of medical records. The learned representation (embeddings) can be used for other predictive tasks involving information from electronic health records.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q099

**How is the dataset of hashtags sourced?**

[Multi-task Pairwise Neural Ranking for Hashtag Segmentation](https://arxiv.org/pdf/1906.00790) · [arXiv](https://arxiv.org/abs/1906.00790)

- **Human reference 1** — 1,268 randomly selected tweets in the Stanford Sentiment Analysis Dataset BIBREF36, all 12,594 unique English hashtags and their associated tweets from the same Stanford dataset
- **Human reference 2** — Stanford Sentiment Analysis Dataset BIBREF36

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | The hashtags are sourced from randomly selected tweets in the Stanford Sentiment Analysis Dataset. The new expert-curated dataset contains all 12,594 unique English hashtags and their associated tweets from that dataset. |
| 2000 | Unanswerable | It consists of English hashtags and associated tweets from the Stanford Sentiment Analysis Dataset: 1,108 unique hashtags from 1,268 randomly selected tweets for STAN, and all 12,594 unique English hashtags from the same dataset for STANlarge. |
| 4000 | 12,594 unique English hashtags and their associated tweets were sourced from the Stanford Sentiment Analysis Dataset; STANsmall contains 1,108 unique English hashtags from 1,268 randomly selected tweets from the same dataset. | The dataset comprises English hashtags and associated tweets from the Stanford Sentiment Analysis Dataset: 1,108 unique hashtags from 1,268 randomly selected tweets for STANsmall, and all 12,594 unique English hashtags for the expert-curated STANlarge dataset. |

## Q100

**Are humans and machine learning systems fooled by the same kinds of illusions?**

[A Surprising Density of Illusionable Natural Speech](https://arxiv.org/pdf/1906.01040) · [arXiv](https://arxiv.org/abs/1906.01040)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | No | No |
| 2000 | No | No |
| 4000 | No | No |

## Q101

**How successful are the approaches used to solve word segmentation in Vietnamese?**

[State-of-the-Art Vietnamese Word Segmentation](https://arxiv.org/pdf/1906.07662) · [arXiv](https://arxiv.org/abs/1906.07662)

- **Human reference 1** — Their accuracy in word segmentation is about 94%-97%.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Existing Vietnamese word-segmentation approaches report accuracies of about 94–97% on their respective corpora. On the shared EVBNews corpus, vnTokenizer achieved 95.6% and JVnSegmenter achieved 93.4%. | Machine-learning approaches using annotated corpora and token-based features achieve about 94%–97% accuracy for Vietnamese word segmentation. Approaches include neural networks, weighted finite-state transducers, support vector machines, and conditional random fields. |
| 2000 | Machine-learning approaches using annotated corpora and token-based features achieve about 94%–97% accuracy. On the EVBNews corpus, vnTokenizer achieved 95.6% and JVnSegmenter 93.4%. | Machine-learning approaches using annotated corpora and token-based features achieve about 94%–97% accuracy. Maximum matching can exceed 90% accuracy with a sufficient dictionary, but it cannot resolve ambiguous or unknown words. |
| 4000 | Vietnamese word-segmentation approaches achieved about 94–97% accuracy on their respective corpora. Maximum matching can exceed 90% with a sufficient dictionary but cannot handle ambiguous or unknown words. Reported SVM results were 94.05% on 8,000 sentences and 97.2% on 45,531 sentences. On EVBNews, vnTokenizer achieved 95.6% and JVnSegmenter 93.4%. | Vietnamese word-segmentation approaches report accuracy of about 94–97% on their respective corpora. SVM achieved 94.05% using 8,000 segmented sentences and 97.2% using 45,531 sentences. On the same EVBNews corpus, vnTokenizer achieved 95.6% and JVnSegmenter 93.4%. Maximum matching can exceed 90% accuracy with a sufficient dictionary, but does not handle ambiguity or unknown words. |

## Q102

**Why challenges does word segmentation in Vietnamese pose?**

[State-of-the-Art Vietnamese Word Segmentation](https://arxiv.org/pdf/1906.07662) · [arXiv](https://arxiv.org/abs/1906.07662)

- **Human reference 1** — Acquire very large Vietnamese corpus and build a classifier with it, design a develop a big data warehouse and analytic framework, build a system to incrementally learn new corpora and interactively process feedback.
- **Human reference 2** — to acquire very large Vietnamese corpus and to use them in building a classifier, design and development of big data warehouse and analytic framework for Vietnamese documents, to building a system, which is able to incrementally learn new corpora and interactively process feedback

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Vietnamese word segmentation is challenging because it must determine meaningful word boundaries in sentences, and performance depends on linguistic knowledge of word context and useful feature extraction. Additional challenges include processing rapidly growing, diverse Vietnamese web data—including Han-Nom, old, and modern Vietnamese—and building systems that can incrementally learn from new corpora and interactively process feedback. | Vietnamese word segmentation must determine meaningful word boundaries from tokens and is a prerequisite for downstream tasks such as term extraction, linguistic analysis, named-entity recognition, POS tagging, chunking, and parsing. Challenges include acquiring very large corpora for classifiers, extracting useful contextual linguistic features, processing rapidly growing and diverse Vietnamese web data, analyzing Han-Nom as well as old and modern Vietnamese documents, and building systems that incrementally learn new corpora and interactively incorporate feedback. |
| 2000 | Vietnamese word segmentation must determine meaningful word boundaries from sequences of morphemes/syllables (tokens), since a word may consist of multiple tokens. Challenges include acquiring very large annotated corpora for supervised classifiers, exploiting linguistic context to extract useful features, processing rapidly growing and diverse Vietnamese document collections (including Han-Nom, old, and modern Vietnamese), and building systems that can incrementally learn new corpora and interactively incorporate feedback. | Vietnamese word segmentation must determine meaningful word boundaries from tokens, handle proper names not present in dictionaries, and cope with inconsistent manually annotated corpora. |
| 4000 | Vietnamese word segmentation must determine meaningful word boundaries among syllable/token units. It is challenged by ambiguous words, unknown words absent from dictionaries, and inconsistencies in manually annotated corpora. | Vietnamese word segmentation must determine meaningful word boundaries among syllable-like tokens, including multi-syllable words. It faces dictionary gaps for unknown words and proper names, word-boundary ambiguities (overlapping and combination ambiguities), and inconsistencies in manually annotated corpora. |

## Q103

**What background do they have?**

[How we do things with words: Analyzing text as social and cultural data](https://arxiv.org/pdf/1907.01468) · [arXiv](https://arxiv.org/abs/1907.01468)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | They have diverse disciplinary backgrounds and research practices. |
| 2000 | They have diverse disciplinary backgrounds and research practices. | They have diverse disciplinary backgrounds and research practices. |
| 4000 | The authors have diverse disciplinary backgrounds and research practices. | The authors have diverse disciplinary backgrounds and research practices. |

## Q104

**what was the baseline?**

[Exploiting Out-of-Domain Parallel Data through Multilingual Transfer Learning for Low-Resource Neural Machine Translation](https://arxiv.org/pdf/1907.03060) · [arXiv](https://arxiv.org/abs/1907.03060)

- **Human reference 1** — pivot-based translation relying on a helping language BIBREF10, nduction of phrase tables from monolingual data BIBREF14 , attentional RNN-based model (RNMT) BIBREF2, Transformer model BIBREF18, bi-directional model BIBREF11, multi-to-multi (M2M) model BIBREF8, back-translation BIBREF17
- **Human reference 2** — M2M Transformer

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Uni-, bi-directional, and M2M NMT baseline systems trained on the given parallel corpus. | A strong baseline for the extremely low-resource Japanese–Russian NMT scenario; the evidence does not specify its exact model or configuration. |
| 2000 | The strong baseline was the M2M Transformer NMT model (b3). | The strong baseline was the multi-to-multi (M2M) Transformer NMT model. |
| 4000 | M2M Transformer NMT model (b3), trained on in-domain parallel data without monolingual data. | The weak baseline was the M2M Transformer NMT model trained without monolingual data; the strong baseline was model #10 established with monolingual data. |

## Q105

**What is the size of this dataset?**

[TWEETQA: A Social Media Focused Question Answering Dataset](https://arxiv.org/pdf/1907.06292) · [arXiv](https://arxiv.org/abs/1907.06292)

- **Human reference 1** — 13,757
- **Human reference 2** — 10,898 articles, 17,794 tweets, and 13,757 crowdsourced question-answer pairs

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 10,898 articles, 17,794 tweets, and 13,757 crowdsourced question-answer pairs. | 10,692 question-answer pairs. |
| 2000 | 10,898 articles, 17,794 tweets, and 13,757 crowdsourced question-answer pairs. | 24,692 question-answer pairs over 17,386 tweets. |
| 4000 | 10,898 articles, 17,794 tweets, and 13,757 crowdsourced question-answer pairs. | 10,898 articles, 17,794 tweets, and 13,757 crowdsourced question-answer pairs. |

## Q106

**Which deep learning architecture do they use for sentence segmentation?**

[Semi-supervised Thai Sentence Segmentation Using Local and Distant Word Representations](https://arxiv.org/pdf/1908.01294) · [arXiv](https://arxiv.org/abs/1908.01294)

- **Human reference 1** — Bi-LSTM-CRF
- **Human reference 2** — Bi-LSTM-CRF

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A deep learning model integrating local n-gram embeddings, distant self-attention representations, and a modified Cross-View Training (CVT) semi-supervised framework. | Bi-LSTM-CRF, with local and distant word representations, stacked bidirectional LSTM and self-attention layers, and a CRF prediction module. |
| 2000 | Bi-LSTM-CRF, enhanced with n-gram embeddings, self-attention modules, and a modified Cross-View Training (CVT) scheme. | Bi-LSTM-CRF, augmented with local n-gram representations and self-attention-based distant word representations. |
| 4000 | Bi-LSTM-CRF augmented with local n-gram embeddings, self-attention–based distant representations, and modified Cross-View Training for semi-supervised learning. | Bi-LSTM-CRF enhanced with n-gram embeddings for local representations and self-attention modules for distant representations, trained with modified Cross-View Training semi-supervised learning. |

## Q107

**what dataset was used?**

[Evaluating Tag Recommendations for E-Book Annotation Using a Semantic Similarity Metric](https://arxiv.org/pdf/1908.04042) · [arXiv](https://arxiv.org/abs/1908.04042)

- **Human reference 1** — 48,705 e-books from 13 publishers, search query logs of 21,243 e-books for 12 months
- **Human reference 2** — E-book annotation data: editor tags, Amazon search terms, and Amazon review keywords.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | An e-book annotation dataset used to generate and evaluate tag recommendations. | The dataset comprised e-book annotations from editor tags for 48,705 e-books from 13 publishers, Amazon search query logs for 21,243 e-books from November 2017 to October 2018, and Amazon review keywords for evaluation from 2,896 e-books from Kiwi, Rowohlt, Fischer, and Droemer. |
| 2000 | Amazon review keywords extracted from Amazon review texts, evaluated for 2,896 e-books. | The dataset comprised e-book annotations from 48,705 e-books with editor tags from 13 publishers; Amazon search query logs for 21,243 e-books over November 2017–October 2018; and Amazon review keywords for evaluation from 2,896 e-books from Kiwi, Rowohlt, Fischer, and Droemer, yielding 33,663 distinct review keywords and an average of 30 keyword assignments per e-book. |
| 4000 | Editor tags from 48,705 e-books, Amazon search terms from 21,243 e-books, and Amazon review keywords for 2,896 e-books used for evaluation. | The dataset comprised e-book annotations collected by HGV GmbH: editor tags for 48,705 e-books from 13 publishers; Amazon search-query logs for 21,243 e-books over November 2017–October 2018; and, for evaluation, Amazon review keywords for 2,896 e-books from Kiwi, Rowohlt, Fischer, and Droemer. |

## Q108

**How was the dataset collected?**

[Multi-class Hierarchical Question Classification for Multiple Choice Science Exams](https://arxiv.org/pdf/1908.05441) · [arXiv](https://arxiv.org/abs/1908.05441)

- **Human reference 1** — from 3rd to 9th grade science questions collected from 12 US states
- **Human reference 2** — Used from science exam questions of the Aristo Reasoning Challenge (ARC) corpus.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The dataset used 7,787 standardized 3rd–9th grade science exam questions from the ARC corpus, drawn from 12 US states over the past decade. Questions were 4-choice multiple-choice items. A taxonomy was developed from the NY Regents syllabus, exam study guides, and 3,370 training questions, then two annotators independently assigned up to two labels per question and manually resolved disagreements. | Unanswerable |
| 2000 | The dataset used 7,787 ARC standardized 3rd–9th grade science exam questions from 12 US states from the past decade. Questions were four-choice multiple choice items. Two annotators independently assigned up to two taxonomy labels per question, then manually resolved all disagreements. The taxonomy began with 9 coarse NY Regents syllabus categories and was expanded using three exam study guides and 3,370 training questions. | The dataset comprised 7,787 science exam questions. Two annotators each annotated the entire dataset over approximately 8 weeks, assigning up to two of 462 hierarchical taxonomy labels per question, selecting the most specific applicable label. Training, development, and test questions were randomly shuffled but presented in grade order (grades 3–9). |
| 4000 | The dataset used 7,787 standardized 3rd–9th grade, four-choice science exam questions from the ARC corpus, drawn from 12 US states over the past decade. Two annotators labeled every question with up to two of 462 hierarchical taxonomy labels, selecting the most specific applicable label. They annotated independently, then manually resolved all disagreements; questions were shuffled across train/development/test sets and presented in grade order. | The dataset comprises 7,787 standardized 3rd–9th grade, four-choice science exam questions from 12 US states from the past decade in the ARC corpus. Questions were labeled using a 462-category, six-level taxonomy developed from the NY Regents syllabus, three exam study guides, and 3,370 training questions. Two annotators independently labeled every question with up to two specific labels, then manually resolved disagreements. |

## Q109

**What is the best model?**

[Named Entity Recognition for Nepali Language](https://arxiv.org/pdf/1908.05828) · [arXiv](https://arxiv.org/abs/1908.05828)

- **Human reference 1** — BiLSTM+CNN(grapheme-level) and BiLSTM+CNN(G)+POS

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Grapheme-level representations combined with BiLSTM models. |
| 2000 | BiLSTM with grapheme-level representations, achieving an overall F1 score of 86.89. | BiLSTM with grapheme-level representations, achieving an overall F1 score of 86.89. |
| 4000 | BiLSTM+CNN(grapheme-level)+POS for the ILPRL dataset; BiLSTM+CNN(grapheme-level) for the OurNepali dataset. | BiLSTM+CNN(grapheme-level) for the OurNepali dataset; BiLSTM+CNN(grapheme-level)+POS for the ILPRL dataset. |

## Q110

**what were the baselines?**

[EmotionX-IDEA: Emotion BERT -- an Affectional Model for Conversation](https://arxiv.org/pdf/1908.06264) · [arXiv](https://arxiv.org/abs/1908.06264)

- **Human reference 1** — BOW-LR, BOW-RF. TFIDF-RF, TextCNN, C-TextCNN
- **Human reference 2** — bag-of-words (BOW), term frequency–inverse document frequency (TFIDF), neural-based word embedding, Logistic Regression (LR), Random Forest (RF), TextCNN BIBREF10 with initial word embedding as GloVe

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | BOW, TFIDF, Logistic Regression, Random Forest, and TextCNN with GloVe word embeddings. | Bag-of-words, TFIDF, neural-based word embedding, Logistic Regression, Random Forest, and TextCNN with GloVe initial word embeddings. |
| 2000 | Bag-of-words (BOW), TFIDF, neural-based word embedding, Logistic Regression, Random Forest, and TextCNN initialized with GloVe word embeddings. | Bag-of-words (BOW), term frequency–inverse document frequency (TFIDF), neural-based word embeddings, Logistic Regression, Random Forest, TextCNN with GloVe-initialized word embeddings, and BERT single-sentence baseline (FriendsBERT-base-s). |
| 4000 | Bag-of-words (BOW), TFIDF, neural-based word embedding with Logistic Regression or Random Forest classifiers, and TextCNN initialized with GloVe embeddings. | Bag-of-words (BOW), term frequency–inverse document frequency (TFIDF), neural word embeddings, Logistic Regression, Random Forest, and TextCNN with GloVe-initialized word embeddings. |

## Q111

**What labels does the dataset have?**

[EmotionX-IDEA: Emotion BERT -- an Affectional Model for Conversation](https://arxiv.org/pdf/1908.06264) · [arXiv](https://arxiv.org/abs/1908.06264)

- **Human reference 1** — Ekman’s six basic emotions, neutral

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 8 basic emotion labels, derived from emotion-wheel emotions, with hashtags such as anger, joy, cry, and sad used as labels. | Ekman’s six basic emotions plus Neutral; utterances without any emotion receiving more than three votes are labeled non-neutral. For EmotionX 2019 evaluation, the label candidates are Joy, Sadness, Anger, and Neutral. |
| 2000 | 8 basic emotion labels from the emotion wheel, including anger, joy, cry, and sad. | Joy, Sadness, Anger, Neutral, Fear, Disgust, Surprise, and non-neutral. |
| 4000 | Ekman’s six basic emotions plus neutral; utterances without any emotion receiving more than three annotator votes are marked “non-neutral.” For EmotionX evaluation, the labels are Joy, Sadness, Anger, and Neutral. | Ekman’s six basic emotions plus neutral; utterances without more than three votes for any emotion are labeled “non-neutral.” For EmotionX evaluation, the labels are Joy, Sadness, Anger, and Neutral. |

## Q112

**Which component has the greatest impact on performance?**

[Message Passing Attention Networks for Document Understanding](https://arxiv.org/pdf/1908.06267) · [arXiv](https://arxiv.org/abs/1908.06267)

- **Human reference 1** — Increasing number of message passing iterations showed consistent improvement in performance - around 1 point improvement compared between 1 and 4 iterations
- **Human reference 2** — Removing the master node deteriorates performance across all datasets

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The master node. | The master node: removing it deteriorates performance across all datasets. |
| 2000 | The master node; removing it deteriorates performance across all datasets. | The master node; removing it deteriorates performance across all datasets. |
| 4000 | The master node: removing it deteriorates performance across all datasets. | The master node: removing it deteriorates performance across all datasets. |

## Q113

**Is the discriminator's reward made available at each step to the generator?**

[ARAML: A Stable Adversarial Training Framework for Text Generation](https://arxiv.org/pdf/1908.07195) · [arXiv](https://arxiv.org/abs/1908.07195)

- **Human reference 1** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | No | Unanswerable |
| 2000 | No | No |
| 4000 | No | No |

## Q114

**What are the datasets used for evaluation?**

[Text Summarization with Pretrained Encoders](https://arxiv.org/pdf/1908.08345) · [arXiv](https://arxiv.org/abs/1908.08345)

- **Human reference 1** — CNN/DailyMail news highlights, New York Times Annotated Corpus, XSum
- **Human reference 2** — the CNN/DailyMail news highlights dataset BIBREF24, the New York Times Annotated Corpus (NYT; BIBREF25), XSum BIBREF22

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CNN/DailyMail, the New York Times Annotated Corpus (NYT), and XSum. | CNN/DailyMail, the New York Times Annotated Corpus (NYT), and XSum. |
| 2000 | CNN/DailyMail, the New York Times Annotated Corpus (NYT), and XSum. | CNN/DailyMail, the New York Times Annotated Corpus (NYT/NYT50), and XSum. |
| 4000 | CNN/DailyMail news highlights, the New York Times Annotated Corpus (NYT), and XSum. | CNN/DailyMail, New York Times Annotated Corpus (NYT), and XSum. |

## Q115

**What are four major corpora of French broadcast?**

[Gender Representation in French Broadcast Corpora and Its Impact on ASR Performance](https://arxiv.org/pdf/1908.08717) · [arXiv](https://arxiv.org/abs/1908.08717)

- **Human reference 1** — ESTER1, ESTER2, ETAPE, REPERE

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | ESTER1, ESTER2, ETAPE, and REPERE. | ESTER1, ESTER2, ETAPE, and REPERE. |
| 2000 | ESTER1, ESTER2, ETAPE, and REPERE. | ESTER1, ESTER2, ETAPE, and REPERE. |
| 4000 | ESTER1, ESTER2, ETAPE, and REPERE. | ESTER1, ESTER2, ETAPE, and REPERE. |

## Q116

**What alternative to Gibbs sampling is used?**

[Open Event Extraction from Online Text using a Generative Adversarial Network](https://arxiv.org/pdf/1908.09246) · [arXiv](https://arxiv.org/abs/1908.09246)

- **Human reference 1** — generator network to capture the event-related patterns

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A discriminator network to distinguish reconstructed documents from original input documents. | CUDA-accelerated generator-network-based event extraction. |
| 2000 | A discriminator network in adversarial training. | A generator network trained adversarially with a discriminator. |
| 4000 | A discriminator network with adversarial training. | A discriminator network with adversarial training. |

## Q117

**What transfer learning tasks are evaluated?**

[Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/pdf/1908.10084) · [arXiv](https://arxiv.org/abs/1908.10084)

- **Human reference 1** — MR, CR, SUBJ, MPQA, SST, TREC, MRPC
- **Human reference 2** — MR: Sentiment prediction for movie reviews snippets on a five start scale BIBREF25. CR: Sentiment prediction of customer product reviews BIBREF26. SUBJ: Subjectivity prediction of sentences from movie reviews and plot summaries BIBREF27. MPQA: Phrase level opinion polarity classification from newswire BIBREF28. SST: Stanford Sentiment Treebank with binary labels BIBREF29. TREC: Fine grained question-type classification from TREC BIBREF30. MRPC: Microsoft Research Paraphrase Corpus from parallel news sources BIBREF31.
- **Human reference 3** — Semantic Textual Similarity, sentiment prediction, subjectivity prediction, phrase level opinion polarity classification, Stanford Sentiment Treebank, fine grained question-type classification.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. |
| 2000 | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. |
| 4000 | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. | MR, CR, SUBJ, MPQA, SST, TREC, and MRPC. |

## Q118

**How much time takes its training?**

[Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/pdf/1908.10084) · [arXiv](https://arxiv.org/abs/1908.10084)

- **Human reference 1** — 20 minutes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | SBERT can be tuned in less than 20 minutes. | Unanswerable |
| 2000 | Less than 20 minutes. | SBERT can be tuned in less than 20 minutes. |
| 4000 | SBERT can be tuned in less than 20 minutes. | Less than 20 minutes. |

## Q119

**What tasks are used for evaluation?**

[Adaptively Sparse Transformers](https://arxiv.org/pdf/1909.00015) · [arXiv](https://arxiv.org/abs/1909.00015)

- **Human reference 1** — four machine translation tasks: German -&gt; English, Japanese -&gt; English, Romanian -&gt; English, English -&gt; German
- **Human reference 2** — four machine translation tasks, IWSLT 2017 German \$\\rightarrow \$ English BIBREF27, KFTT Japanese \$\\rightarrow \$ English BIBREF28, WMT 2016 Romanian \$\\rightarrow \$ English BIBREF29, WMT 2014 English \$\\rightarrow \$ German BIBREF30

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | IWSLT 2017 German→English, KFTT Japanese→English, WMT 2016 Romanian→English, and WMT 2014 English→German. | Four machine translation tasks. |
| 2000 | German→English, Japanese→English, Romanian→English, and English→German machine translation. | Four machine translation tasks: ro→en, en→de, de→en, and ja→en. |
| 4000 | Four machine translation tasks: IWSLT 2017 German→English, KFTT Japanese→English, WMT 2016 Romanian→English, and WMT 2014 English→German. | Four machine translation tasks: IWSLT 2017 German→English, KFTT Japanese→English, WMT 2016 Romanian→English, and WMT 2014 English→German. |

## Q120

**How do their models decide how much improtance to give to the output words?**

[Towards Understanding Neural Machine Translation with Word Importance](https://arxiv.org/pdf/1909.00326) · [arXiv](https://arxiv.org/abs/1909.00326)

- **Human reference 1** — Given the contribution matrix, we can obtain the word importance of each input word to the entire output sentence.
- **Human reference 2** — They compute the gradient of the output at each time step with respect to the input words to decide the importance.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | For each input word, they aggregate its contribution values to all output words using summation, then normalize the sums with Softmax. Negative contribution values indicate negative effects on an output word. | Unanswerable |
| 2000 | They aggregate each input word’s contribution values to all output words by summation, then normalize the sums with Softmax. Negative contribution indicates a negative effect on an output word. | They use integrated gradients to attribute each output prediction to input-word embeddings, integrating first-order derivatives from a baseline input to the actual input. |
| 4000 | For each input word, they sum its contribution values across all output words, then normalize these sums with a Softmax function to obtain word importance. Negative contribution values indicate negative effects on an output word. | They compute each input word’s contribution to every output word using integrated gradients: gradients of the output probability with respect to the input-word embedding are integrated from a zero-embedding baseline to the actual input. Contributions are summed across all output words for each input word, then normalized with Softmax to yield input-word importance. Negative contribution values indicate negative effects on an output word. |

## Q121

**How do they measure which words are under-translated by NMT models?**

[Towards Understanding Neural Machine Translation with Word Importance](https://arxiv.org/pdf/1909.00326) · [arXiv](https://arxiv.org/abs/1909.00326)

- **Human reference 1** — They measured the under-translated words with low word importance score as calculated by Attribution. method
- **Human reference 2** — we ask ten human annotators to manually label the under-translated input words, and at least two annotators label each input-hypothesis pair

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They estimate input-word importance using a gradient-based attribution method. Under-translated words are identified as words with much lower importance because they contribute little to the NMT output, and detection is evaluated by comparing the least-important words with human-annotated under-translated words. | They use gradient-based word-importance attribution, assigning each input word an importance score based on its influence on the NMT output; these importance scores serve as indicators of under-translated input words. |
| 2000 | They estimate input-word importance with a gradient-based attribution method and identify words with the least importance as under-translated, since such words contribute little to the NMT output. They compare these least-important words with human-annotated under-translated words. | They estimate input-word importance using integrated gradients that attribute NMT outputs to each input word. Under-translated words are identified as those with the lowest importance, since they contribute little to the generated output, and are compared against human-annotated under-translated words. |
| 4000 | They estimate each input word’s importance using a gradient-based integrated-gradients attribution method. Words with much lower importance—i.e., contributing little to the NMT output—are identified as likely under-translated, and are compared with human-annotated under-translated words. | They estimate input-word importance with integrated gradients, attributing NMT outputs to each input word. Under-translated words are identified as words with much smaller—i.e., least—importance, because they contribute little to the generated output. They compare these least-important words with human-annotated under-translated words. |

## Q122

**What experiments are proposed to test that upper layers produce context-specific embeddings?**

[How Contextual are Contextualized Word Representations? Comparing the Geometry of BERT, ELMo, and GPT-2 Embeddings](https://arxiv.org/pdf/1909.00512) · [arXiv](https://arxiv.org/abs/1909.00512)

- **Human reference 1** — They measure self-similarity, intra-sentence similarity and maximum explainable variance of the embeddings in the upper layers.
- **Human reference 2** — They plot the average cosine similarity between uniformly random words increases exponentially from layers 8 through 12. They plot the average self-similarity of uniformly randomly sampled words in each layer of BERT, ELMo, and GPT-2 and shown that the higher layer produces more context-specific embeddings. They plot that word representations in a sentence become more context-specific in upper layers, they drift away from one another.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Measure and compare average self-similarity—anisotropy-adjusted cosine similarity of the same word’s representations across different contexts—at each layer of BERT, ELMo, and GPT-2. Lower self-similarity in higher layers indicates more context-specific embeddings. | Measure each layer’s anisotropy-adjusted self-similarity: the average cosine similarity of a word’s representations across different contexts. Lower self-similarity indicates greater context-specificity. Also compare intra-sentence word similarity across layers. |
| 2000 | Comparing average self-similarity of randomly sampled words across layers of BERT, ELMo, and GPT-2, with cosine similarities adjusted for anisotropy. | Measure, across layers, (1) word self-similarity: the anisotropy-adjusted average cosine similarity of a word’s representations in different contexts; and (2) intra-sentence similarity: the anisotropy-adjusted average cosine similarity of word representations within a sentence to their mean. |
| 4000 | Average anisotropy-adjusted self-similarity of uniformly randomly sampled words is plotted across layers of BERT, ELMo, and GPT-2. Lower self-similarity for the same word across different contexts indicates greater context-specificity; the experiment finds lower self-similarity in higher layers. | Measure anisotropy-adjusted self-similarity: average cosine similarity between representations of the same word in different contexts, across layers. Lower self-similarity in higher layers indicates greater context-specificity. Measure anisotropy-adjusted intra-sentence similarity: average cosine similarity of word representations within a sentence to their mean, across layers, to determine how increasing context-specificity manifests geometrically. |

## Q123

**What labels for antisocial events are available in datasets?**

[Trouble on the Horizon: Forecasting the Derailment of Online Conversations as they Develop](https://arxiv.org/pdf/1909.01362) · [arXiv](https://arxiv.org/abs/1909.01362)

- **Human reference 1** — The Conversations Gone Awry dataset is labelled as either containing a personal attack from withint (i.e. hostile behavior by one user in the conversation directed towards another) or remaining civil throughout. The Reddit Change My View dataset is labelled with whether or not a coversation eventually had a comment removed by a moderator for violation of Rule 2: "Don't be rude or hostile to others users."

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Personal attacks; “rude or hostile” behavior requiring moderator action; harassment; cyberbullying; general aggression; deception; disagreement. | Wikipedia: crowdworker labels for conversations containing a personal attack versus remaining civil throughout. Reddit ChangeMyView: whether a conversation eventually had a comment removed by a moderator for violating Rule 2 (“Don't be rude or hostile to other users”). |
| 2000 | Personal attacks in Wikipedia Talk Page conversations; moderator removal for “rude or hostile” behavior (Rule 2 violation) in ChangeMyView conversations. | Wikipedia: crowdworker labels for conversations containing a personal attack versus remaining civil throughout. CMV: whether a conversation eventually had a comment removed by a moderator for violating Rule 2 (“Don't be rude or hostile to other users”). |
| 4000 | Wikipedia: crowdworker labels for whether conversations contain a personal attack or remain civil throughout. ChangeMyView: whether a conversation eventually has a comment removed by a moderator for “rude or hostile” behavior (Rule 2 violation). | Wikipedia conversations are labeled as containing a personal attack or remaining civil throughout. ChangeMyView conversations are labeled by whether a comment was eventually removed by a moderator for violating Rule 2, “Don't be rude or hostile to other users.” |

## Q124

**what was the baseline?**

[Context-Aware Monolingual Repair for Neural Machine Translation](https://arxiv.org/pdf/1909.01383) · [arXiv](https://arxiv.org/abs/1909.01383)

- **Human reference 1** — MT system on the data released by BIBREF11
- **Human reference 2** — Transformer base, two-pass CADec model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The baseline was a Transformer base MT system trained on 6 million English–Russian OpenSubtitles2018 sentence pairs with subtitle-frame overlap of at least 0.9. | The baseline was a sentence-level Transformer base NMT system trained on 6 million English–Russian OpenSubtitles2018 sentence pairs with subtitle-frame time overlap of at least 0.9. |
| 2000 | The baseline was a Transformer base sentence-level MT system trained on 6 million English–Russian OpenSubtitles2018 sentence pairs with subtitle-frame time overlap of at least 0.9. | The baseline was a sentence-level context-agnostic Transformer-base MT system trained on 6 million English–Russian OpenSubtitles2018 sentence pairs. |
| 4000 | A context-agnostic sentence-level Transformer-base MT system trained on 6 million English–Russian subtitle sentence pairs. | A context-agnostic sentence-level Transformer base MT system trained on 6 million English–Russian sentence pairs. |

## Q125

**What is the strong baseline?**

[Table-to-Text Generation with Effective Hierarchical Encoder on Three Dimensions (Row, Column and Time)](https://arxiv.org/pdf/1909.02304) · [arXiv](https://arxiv.org/abs/1909.02304)

- **Human reference 1** — Conditional Copy (CC) model
- **Human reference 2** — delayed copy model (DEL), template system (TEM), conditional copy (CC), NCP+CC (NCP)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Conditional Copy (CC), an LSTM decoder with attention and conditional copy. | Seq2Seq model with attention and conditional copy. |
| 2000 | A Seq2Seq model with attention and conditional copy. | Conditional Copy (CC) Seq2Seq model with attention and conditional copy. |
| 4000 | Conditional Copy (CC) model. | Conditional Copy (CC) model. |

## Q126

**Why is lemmatization not necessary in English?**

[To lemmatize or not to lemmatize: how word normalisation affects ELMo performance in word sense disambiguation](https://arxiv.org/pdf/1909.03135) · [arXiv](https://arxiv.org/abs/1909.03135)

- **Human reference 1** — Advanced neural architectures and contextualized embedding models learn how to handle spelling and morphology variations.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The evidence does not explain why; it only states that for English the differences are negligible. | English has simple morphology, so lemmatization produces negligible differences in ELMo word-sense-disambiguation performance. |
| 2000 | English has simple morphology, and ELMo’s character-based representations can handle its spelling and morphological variations; experiments found differences from lemmatization negligible. | English has relatively simple morphology, and ELMo’s handling of inflectional variation makes lemmatization yield negligible WSD differences. |
| 4000 | English has simple morphology, so lemmatization produces negligible WSD differences that appear to be mere fluctuations. | English has simple morphology, so lemmatization produces only negligible WSD differences; ELMo can handle its limited inflectional variation from raw tokens. |

## Q127

**What other examples of morphologically-rich languages do the authors give?**

[To lemmatize or not to lemmatize: how word normalisation affects ELMo performance in word sense disambiguation](https://arxiv.org/pdf/1909.03135) · [arXiv](https://arxiv.org/abs/1909.03135)

- **Human reference 1** — Russian
- **Human reference 2** — Russian

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Russian. | Unanswerable |
| 4000 | Unanswerable | No specific other languages; they refer generally to more strongly inflected languages like Russian. |

## Q128

**What BERT model do they test?**

[Symmetric Regularization based BERT for Pair-wise Semantic Reasoning](https://arxiv.org/pdf/1909.03405) · [arXiv](https://arxiv.org/abs/1909.03405)

- **Human reference 1** — BERTbase
- **Human reference 2** — BERTbase

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | BERTBase model. | BERTBase, BERTBase with whole word masking, and BERT-wwm. |
| 2000 | BERTbase: 12 layers, 12 self-attention heads, hidden size 768. | BERTBase, including BERTBase with whole-word masking. |
| 4000 | BERTbase: 12 layers, 12 self-attention heads, hidden size 768. | BERTBase: 12 layers, 12 self-attention heads, hidden size 768. |

## Q129

**What is this method improvement over the best performing state-of-the-art?**

[Clickbait? Sensational Headline Generation with Auto-tuned Reinforcement Learning](https://arxiv.org/pdf/1909.03582) · [arXiv](https://arxiv.org/abs/1909.03582)

- **Human reference 1** — absolute improvement of 18.2% over the Pointer-Gen baseline

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 18.2% absolute improvement over the Pointer-Gen baseline. | 18.2% absolute improvement in sensationalism score over the Pointer-Gen baseline (60.8% vs. 42.6%). |
| 2000 | 18.2% absolute improvement over the Pointer-Gen baseline. | 18.2% absolute improvement in sensationalism score over the Pointer-Gen baseline, achieving 60.8%. |
| 4000 | 18.2% absolute improvement in sensationalism score over the Pointer-Gen baseline, achieving 60.8%. | Unanswerable |

## Q130

**Which baselines are used for evaluation?**

[Clickbait? Sensational Headline Generation with Auto-tuned Reinforcement Learning](https://arxiv.org/pdf/1909.03582) · [arXiv](https://arxiv.org/abs/1909.03582)

- **Human reference 1** — Pointer-Gen, Pointer-Gen+Pos, Pointer-Gen+Same-FT, Pointer-Gen+Pos-FT, Pointer-Gen+RL-ROUGE, Pointer-Gen+RL-SEN

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Pointer-Gen, Pointer-Gen+Pos, Pointer-Gen+Same-FT, Pointer-Gen+Pos-FT, Pointer-Gen-RL+ROUGE, and Pointer-Gen-RL-SEN. | Pointer-Gen; Pointer-Gen+Pos; Pointer-Gen+Same-FT; Pointer-Gen+Pos-FT; Pointer-Gen+RL-ROUGE; Pointer-Gen+RL-SEN; Test set headlines. |
| 2000 | Pointer-Gen; Pointer-Gen+Pos; Pointer-Gen+Same-FT; Pointer-Gen+Pos-FT; Pointer-Gen+RL-ROUGE; Pointer-Gen+RL-SEN. | Pointer-Gen; Pointer-Gen+Pos; Pointer-Gen+Same-FT; Pointer-Gen+Pos-FT; Pointer-Gen+RL-ROUGE; Pointer-Gen+RL-SEN; and test-set headlines. Common strong summarization baselines were also used for ROUGE comparison, but they are not named in the evidence. |
| 4000 | Pointer-Gen; Pointer-Gen+Pos; Pointer-Gen+Same-FT; Pointer-Gen+Pos-FT; Pointer-Gen+RL-ROUGE; Pointer-Gen+RL-SEN; test-set headlines. | Pointer-Gen; Pointer-Gen+Pos; Pointer-Gen+Same-FT; Pointer-Gen+Pos-FT; Pointer-Gen+RL-ROUGE; Pointer-Gen+RL-SEN; test-set headlines. |

## Q131

**How did the authors find ironic data on twitter?**

[A Neural Approach to Irony Generation](https://arxiv.org/pdf/1909.06200) · [arXiv](https://arxiv.org/abs/1909.06200)

- **Human reference 1** — They developed a classifier to find ironic sentences in twitter data
- **Human reference 2** — by crawling

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | They crawled over 2 million tweets from Twitter to build the dataset. |
| 2000 | They crawled over 2 million English tweets from Twitter using GetOldTweets-python to build a dataset containing 262,755 ironic and 112,330 non-ironic tweets. | They crawled over 2M English tweets from Twitter, removed retweets and non-English tweets, and preprocessed the text. The provided evidence does not state how tweets were identified as ironic. |
| 4000 | They crawled over 2 million English tweets from Twitter, preprocessed them, then used a one-layer LSTM classifier trained on the SemEval-2018 Task 3 irony dataset to classify tweets as ironic or non-ironic. This yielded 262,755 ironic tweets. | They crawled over 2 million English tweets, preprocessed them, and used a one-layer LSTM irony classifier trained on the SemEval-2018 Task 3 dataset to classify tweets as ironic or non-ironic. This yielded 262,755 ironic tweets. |

## Q132

**What are the baselines?**

[Bridging the Gap between Pre-Training and Fine-Tuning for End-to-End Speech Translation](https://arxiv.org/pdf/1909.07575) · [arXiv](https://arxiv.org/abs/1909.07575)

- **Human reference 1** — Vanilla ST baseline, encoder pre-training, in which the ST encoder is initialized from an ASR model, decoder pre-training, in which the ST decoder is initialized from an MT model, encoder-decoder pre-training, where both the encoder and decoder are pre-trained, many-to-many multi-task model where the encoders and decoders are derived from pre-trained ASR and MT models, Triangle+pre-train: BIBREF18 DBLP:conf/naacl/AnastasopoulosC18 proposed a triangle multi-task strategy for speech translation
- **Human reference 2** — Vanilla ST baseline, Pre-training baselines, Multi-task baselines, Many-to-many+pre-training, Triangle+pre-train
- **Human reference 3** — Vanilla ST baseline: The vanilla ST BIBREF9 has only a speech encoder and a decoder. It is trained from scratch on the ST-TED corpus. Pre-training baselines: We conduct three pre-training baseline experiments: 1) encoder pre-training, in which the ST encoder is initialized from an ASR model; 2) decoder pre-training, in which the ST decoder is initialized from an MT model; and 3) encoder-decoder pre-training, where both the encoder and decoder are pre-trained. The ASR model has the same architecture with vanilla ST model, trained on the mixture of ST-TED and TED-LIUM2 corpus. The MT model has a text encoder and decoder with the same architecture of which in TCEN. It is first trained on WMT data (out-of-domain) and then fine-tuned on in-domain data. Multi-task baselines: We also conduct three multi-task baseline experiments including one-to-many setting, many-to-one setting, and many-to-many setting. In the first two settings, we train the model with \$\\alpha \_{st}=0.75\$ while \$\\alpha \_{asr}=0.25\$ or \$\\alpha \_{mt}=0.25\$. For many-to-many setting, we use \$\\alpha \_{st}=0.6, \\alpha \_{asr}=0.2\$ and \$\\alpha \_{mt}=0.2\$.. For MT task, we use only in-domain data. Many-to-many+pre-training: We train a many-to-many multi-task model where the encoders and decoders are derived from pre-trained ASR and MT models.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Vanilla ST baseline trained from scratch; encoder pre-training (ST encoder initialized from an ASR model); decoder pre-training (ST decoder initialized from an MT model); encoder-decoder pre-training; and cascaded ASR+MT systems, with or without ASR-output sentence re-segmentation. | Vanilla ST; encoder pre-training; decoder pre-training; encoder-decoder pre-training; one-to-many, many-to-one, and many-to-many multi-task models; many-to-many with pre-training; and Triangle with pre-training. |
| 2000 | Vanilla ST; encoder pre-training; decoder pre-training; encoder-decoder pre-training; one-to-many, many-to-one, and many-to-many multi-task models; many-to-many+pre-training; triangle+pre-train; and cascaded systems with or without sentence re-segmentation. | Vanilla ST; encoder pre-training; decoder pre-training; encoder-decoder pre-training; one-to-many, many-to-one, and many-to-many multi-task models; many-to-many with pre-training; Triangle with pre-training; and cascaded ASR+MT systems, with and without ASR-output re-segmentation. |
| 4000 | Vanilla ST; encoder pre-training; decoder pre-training; encoder-decoder pre-training; one-to-many multi-task; many-to-one multi-task; many-to-many multi-task; many-to-many+pre-training; and triangle+pre-train. | Vanilla ST; encoder pre-training; decoder pre-training; encoder-decoder pre-training; one-to-many multi-task; many-to-one multi-task; many-to-many multi-task; many-to-many with pre-training; Triangle with pre-training; and cascaded ASR+MT systems, including cascaded+re-seg. |

## Q133

**What do they mean by global and local context?**

[Extractive Summarization of Long Documents by Combining Global and Local Context](https://arxiv.org/pdf/1909.08089) · [arXiv](https://arxiv.org/abs/1909.08089)

- **Human reference 1** — global (the whole document), local context (e.g., the section/topic)
- **Human reference 2** — global (the whole document) and the local context (e.g., the section/topic)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Global context is a representation of the whole document. Local context is contextual information within the current topic segment containing a sentence. | Global context is the representation of the whole document, formed by concatenating the last hidden states of the forward and backward document-encoder RNNs. Local context is the representation of the current topic segment, computed using LSTM-Minus. |
| 2000 | Global context is a representation of the whole document. Local context is a representation of the context within the current topic segment containing a sentence. | Global context is a distributed representation of the whole document. Local context is a distributed representation of the current topic or section containing the sentence. |
| 4000 | Global context is a representation of the whole document. Local context is a representation of the topic segment or section in which a sentence occurs, capturing contextual information within that segment. | Global context is a representation of the whole document, computed by concatenating the final forward and backward GRU states. Local context is a representation of the topic segment/section containing a sentence, computed with LSTM-Minus as differences between GRU hidden states at the segment boundaries. |

## Q134

**How they utilize LDA and Gibbs sampling to evaluate ISWC and WWW publications?**

[Natural Language Processing via LDA Topic Model in Recommendation Systems](https://arxiv.org/pdf/1909.09551) · [arXiv](https://arxiv.org/abs/1909.09551)

- **Human reference 1** — the LDA approaches to recommendation systems and given the importance of research, we have studied recent impressive articles on this subject and presented a taxonomy of recommendation systems based on LDA of the recent research, we evaluated ISWC and WWW conferences articles from DBLP website and used the Gibbs sampling algorithm as an evaluation parameter
- **Human reference 2** — discover the trends of the topics and find relationship between LDA topics and paper features and generate trust tags, learn a LDA model with 100 topics; \$\\alpha =0.01\$, \$\\beta = 0.01\$ and using Gibbs sampling as a parameter estimation

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They extracted ISWC and WWW publications from DBLP for 2013–2017, using article titles and abstracts. They trained a 100-topic LDA model in MALLET with α = 0.01 and β = 0.01, using Gibbs sampling for parameter estimation. The discovered topics and their top 20 words were analyzed to identify research fields, topic trends, relationships between LDA topics and paper features, and to generate trust tags. | They applied the LDA algorithm with Gibbs sampling to ISWC and WWW conference publications from 2013–2017 to extract topics and evaluate topic trends in the publications. |
| 2000 | They applied MALLET to abstracts and titles of ISWC and WWW papers from DBLP (2013–2017), learning a 100-topic LDA model with α = 0.01 and β = 0.01. Gibbs sampling was used for parameter estimation/inference. The discovered topic-word distributions were used to identify research fields, analyze topic trends and relationships with paper features, and generate trust tags. | They extracted titles and abstracts of ISWC and WWW conference publications from DBLP for 2013–2017, implemented LDA inference and topic modeling with MALLET, and used Gibbs sampling as the inference/evaluation algorithm to discover topic trends, relationships between LDA topics and paper features, researchers’ interests, and trust tags. |
| 4000 | They extracted ISWC and WWW publications from DBLP for 2013–2017, using article titles and abstracts. They learned a 100-topic LDA model with α = 0.01 and β = 0.01, using Gibbs sampling for parameter estimation/inference, to discover topic trends, relate LDA topics to paper features, identify research interests, and generate trust tags. | They extracted titles and abstracts of ISWC and WWW conference publications from DBLP for 2013–2017, implemented inference and topic modeling with MALLET, and learned an LDA model with 100 topics (α = 0.01, β = 0.01), using Gibbs sampling for parameter estimation. The evaluation aimed to discover topic trends, relationships between LDA topics and paper features, researchers’ interests, and generate trust tags. |

## Q135

**How do profile changes vary for influential leads and their followers over the social movement?**

[Is change the only constant? Profile change perspective on #LokSabhaElections2019](https://arxiv.org/pdf/1909.10012) · [arXiv](https://arxiv.org/abs/1909.10012)

- **Human reference 1** — Influential leaders are more likely to change their profile attributes than their followers; the leaders do not change their usernames, while their followers change their usernames a lot; the leaders tend to make new changes related to previous attribute values, while the followers make comparatively less related changes to previous attribute values.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Political handles made more profile-attribute changes than follower handles. Most users made at most 4 changes, and profile images were the most frequently changed attribute for both groups. About 80% of follower changes were related to #LokSabhaElections2019, while political handles often changed back and forth between attributes expressing active support for a political party or leader. | Influential political leaders acted as catalysts by adding “Chowkidar” to profile attributes, prompting widespread follower adoption. In set S, 260,607 instances added “Chowkidar” or variants to display names; 14,409 added it to descriptions and 12,651 to usernames. Most users changed only one attribute. After Narendra Modi removed “Chowkidar” on 23 May and urged others to do so, the majority of set S also removed it, though some continued adding it. |
| 2000 | Influential political handles made more profile-attribute changes than follower handles, while most users made at most 4 changes. Profile images were the most frequently changed attribute for both groups. Political handles often switched back and forth between the same attributes, typically to signal active support for a party or leader. About 80% of follower changes during collection related to #LokSabhaElections2019. | Political handles were much more likely than followers to change profiles: over 9 snapshots, 54.9% of political accounts made at least one change versus about 3% of follower accounts, and political accounts made 75.32% profile changes on average—about 25 times more than followers. Their change patterns also differed. Political handles most often changed profile images, followed by display names, with a sharp display-name-change increase on 23 May 2019 when Narendra Modi and others removed “Chowkidar”; none changed usernames. Followers most often changed profile images (nearly 34% of changes) and locations (25%), and many changed usernames, including 1,711 users who reverted to a prior name after adding election-related keywords. |
| 4000 | Political handles changed profile attributes far more than followers: 54.9% of political accounts made at least one change versus about 3% of followers over the same 9 snapshots, with political accounts making changes at a rate 25 times higher. Profile image was the most changed attribute for both groups; followers also frequently changed location. Political handles made 974 changes across 61 snapshots and none changed usernames. | Influential political handles were much more likely to change profiles: 54.9% made at least one change over 9 snapshots versus 3% of followers, and they made profile changes at a rate 25 times higher. Political handles most often changed profile images, then display names, and did not change usernames; followers most often changed profile images (nearly 34%) and locations (25%), with many changing usernames. Political handles’ changes tended to remain related to prior attribute values, whereas followers made comparatively less related, more significant changes. |

## Q136

**What state-of-the-art compression techniques were used in the comparison?**

[Extreme Language Model Compression with Optimal Subwords and Shared Projections](https://arxiv.org/pdf/1909.11687) · [arXiv](https://arxiv.org/abs/1909.11687)

- **Human reference 1** — baseline without knowledge distillation (termed NoKD), Patient Knowledge Distillation (PKD)
- **Human reference 2** — NoKD, PKD, BERTBASE teacher model

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | PKD (Patient Knowledge Distillation) baselines: 3-layer and 6-layer PKD models. | Unanswerable |
| 2000 | PKD baselines: 3-layer and 6-layer models. | Matrix approximation, parameter pruning/sharing, weight quantization, and knowledge distillation. |
| 4000 | PKD (Patient Knowledge Distillation) and NoKD fine-tuning-from-scratch baselines. | PKD and NoKD baselines. |

## Q137

**What language(s) is/are represented in the dataset?**

[Attention-based method for categorizing different types of online harassment language](https://arxiv.org/pdf/1909.13104) · [arXiv](https://arxiv.org/abs/1909.13104)

- **Human reference 1** — english
- **Human reference 2** — english

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | English. | Unanswerable |
| 2000 | English. | English. |
| 4000 | English. | English. |

## Q138

**What dataset is used for this work?**

[Attention-based method for categorizing different types of online harassment language](https://arxiv.org/pdf/1909.13104) · [arXiv](https://arxiv.org/abs/1909.13104)

- **Human reference 1** — Twitter dataset provided by the organizers
- **Human reference 2** — The dataset from the SociaL Media And Harassment Competition of the ECML PKDD 2019 Conference.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A dataset of tweets categorized as harassment and non-harassment, with harassment subdivided into indirect, sexual, and physical harassment. | A Twitter dataset published for the “First workshop on categorizing different types of online harassment languages in social media,” with train, validation, and test sets. It contains harassment and non-harassment tweets; harassment tweets are categorized as indirect, sexual, or physical harassment. |
| 2000 | A Twitter dataset published for the “First workshop on categorizing different types of online harassment languages in social media,” with train, validation, and test sets. It includes harassment and non-harassment tweets; harassment is subdivided into indirect, sexual, and physical harassment. | A Twitter dataset published for the First Workshop on Categorizing Different Types of Online Harassment Language in Social Media, with train, validation, and test sets. It includes harassment and non-harassment tweets; harassment is subdivided into indirect, sexual, and physical harassment. |
| 4000 | The Twitter dataset from the First Workshop on Categorizing Different Types of Online Harassment Languages in Social Media, containing train, validation, and test sets labeled as harassment or non-harassment, with harassment subcategories of indirect, sexual, and physical harassment. | The Twitter dataset published for the First Workshop on Categorizing Different Types of Online Harassment Languages in Social Media, with train, validation, and test sets. It includes harassment and non-harassment tweets; harassment is subdivided into indirect, sexual, and physical harassment. |

## Q139

**What evaluation criteria and metrics were used to evaluate the generated text?**

[Template-free Data-to-Text Generation of Finnish Sports News](https://arxiv.org/pdf/1910.01863) · [arXiv](https://arxiv.org/abs/1910.01863)

- **Human reference 1** — BLEU , NIST , METEOR , ROUGE-L, CIDEr , evaluation script, automatic evaluation, human evaluation, minimum edit evaluation, word error rate (WER), factual errors and their types, fluency issues, acceptability of the output for production use in a news agency
- **Human reference 2** — BLEU, NIST, METEOR, ROUGE-L, CIDEr

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Evaluation used word error rate against journalist-edited output deemed ready for post-editing and output deemed ready for direct release, with and without punctuation. It also used BLEU and four other automatic metrics on event-level generation, comparing each generated event description with its reference text under gold-standard event selection. Manual assessment considered fluency, grammaticality, factual correctness, and post-editing effort. | Automatic evaluation compared each generated event description with its reference text at event level, after detokenizing output. Metrics included five automatic metrics, including BLEU; test-set BLEU was 19.67. Human evaluation assessed acceptability for production use by STT journalists, including usability as a machine-generated news channel, suitability as a draft requiring minor post-editing, and readiness for direct publication. |
| 2000 | Automatic evaluation used BLEU, NIST, METEOR, ROUGE-L, and CIDEr, comparing generated event descriptions with reference text; hockey generation was evaluated at the event level with gold-standard event selection. BLEU was also used for initial hyperparameter tuning, though final settings were manually selected to balance fluency and factual correctness. Human evaluation examined 59 randomly selected test games through minimum-edit correction. Word error rate (WER)—insertions, substitutions, and deletions divided by reference-token length—measured editing effort, reported both with and without punctuation. Evaluation also assessed factual-error types, grammatical errors, fluency, and whether output was ready for post-editing or direct release. | Automatic evaluation used BLEU, NIST, METEOR, ROUGE-L, and CIDEr, comparing generated event descriptions with reference texts; hockey evaluation used gold-standard event selection and reported BLEU. Human evaluation assessed factual and grammatical correctness, usability for production, repetition, fluency, and missing important facts. Editing effort was measured with word error rate (WER), including versions with and without punctuation. |
| 4000 | Automatic evaluation used BLEU, NIST, METEOR, ROUGE-L, and CIDEr, comparing generated event descriptions with reference text under gold-standard event selection. Human evaluation used: - Minimum-edit evaluation: correction of factual and grammatical errors; word error rate (WER), defined as insertions, substitutions, and deletions divided by reference-token length. - Factual-correctness evaluation: factual errors and their types. - Product-readiness evaluation: journalist editing for a post-editing draft or direct publication, with WER against the edited outputs; edits also addressed repetition, fluency, and omitted important facts. | Automatic evaluation used BLEU, NIST, METEOR, ROUGE-L, and CIDEr. Hockey generation was evaluated at event level against a single reference text after detokenization; BLEU was 19.67 on the test set. E2E evaluation compared outputs with multiple references using the maximum score, and also used single-reference comparisons. Human evaluation on 59 test games assessed minimum edits for factual and grammatical correctness using word error rate (WER), and product readiness for post-editing or direct publication. WER counted insertions, substitutions, and deletions per reference-token length. Factual correctness was assessed by the proportion of generated events without factual errors; fluency, repetition, and usability were also evaluated through journalist edits. |

## Q140

**How they extract "structured answer-relevant relation"?**

[Improving Question Generation With to the Point Context](https://arxiv.org/pdf/1910.06036) · [arXiv](https://arxiv.org/abs/1910.06036)

- **Human reference 1** — Using the OpenIE toolbox and applying heuristic rules to select the most relevant relation.
- **Human reference 2** — off-the-shelf toolbox of OpenIE

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They use an off-the-shelf OpenIE toolbox to derive structured answer-relevant relations from sentences, retaining n-ary relation extractions with secondary arguments to keep them informative and avoid many similar relations at different granularities. | They use an off-the-shelf OpenIE toolbox to extract n-ary relations from sentences, join all relation arguments into a sequence, and select one relation by: (1) maximum token overlap with the answer, (2) highest OpenIE confidence, and (3) maximum non-stop words. If OpenIE extracts no relation, they use the original sentence as the context. |
| 2000 | They use an off-the-shelf OpenIE toolbox to extract multiple n-ary relations from a sentence, then select the relation most relevant to the answer using carefully designed heuristic rules. | They use an off-the-shelf OpenIE toolbox to extract n-ary relations from the sentence, join all relation arguments into a sequence, and select one relation by, in order: maximum token overlap with the answer, highest OpenIE confidence, and most non-stop words. If OpenIE extracts no relation, they use the original sentence as the relation context. |
| 4000 | They apply an off-the-shelf OpenIE tool to extract n-ary relations from the sentence, join all relation arguments into a sequence, and select one relation by: (1) maximum token overlap with the answer, (2) highest OpenIE confidence, and (3) maximum non-stop words. If no relation is extracted, they use the sentence itself as the context. | They use an off-the-shelf OpenIE toolbox to extract n-ary relations from the input sentence, joining all relation arguments into a sequence. If multiple relations are extracted, they select one by, in order: maximal token overlap with the answer, highest OpenIE confidence score, and most non-stop words. If OpenIE extracts no relation, they use the original sentence as the relation context. |

## Q141

**Which approach out of two proposed in the paper performed better in experiments?**

[Contextual Joint Factor Acoustic Embeddings](https://arxiv.org/pdf/1910.07601) · [arXiv](https://arxiv.org/abs/1910.07601)

- **Human reference 1** — CJFA encoder
- **Human reference 2** — CJFA encoder

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CJFA (contextual joint factor analysis) performed better than CJFS in the experiments. | CJFA (contextual joint factor analysis) encoder performed better overall, significantly outperforming the other approaches in both phone classification and speaker recognition. |
| 2000 | Contextual joint factor analysis (CJFA) encoder performed better overall, significantly outperforming the contextual joint factor synthesis (CJFS) encoder in phone classification and achieving better speaker-recognition results. | CJFA (contextual joint factor analysis) encoder performed better than CJFS in the experiments, significantly for phone classification and on all speaker-recognition tasks. |
| 4000 | CJFA (contextual joint factor analysis) performed better overall, significantly outperforming CJFS in phone classification and performing better in speaker recognition. | Contextual Joint Factor Analysis (CJFA) performed better overall, significantly outperforming CJFS in phone classification and performing better in speaker recognition. |

## Q142

**What baseline models are used?**

[Follow Alice into the Rabbit Hole: Giving Dialogue Agents Understanding of Human Level Attributes.](https://arxiv.org/pdf/1910.08293) · [arXiv](https://arxiv.org/abs/1910.08293)

- **Human reference 1** — the Poly-encoder from BIBREF7 humeau2019real, Feed Yourself BIBREF13 is an open-domain dialogue agent with a self-feeding model, Kvmemnn BIBREF14 is a key-value memory network with a knowledge base that uses a key-value retrieval mechanism to train over multiple domains simultaneously, We compare against four dialogue system baselines: Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on the Persona-Chat dataset using the same training hyperparameters (including learning rate scheduler and length capping settings) described in Section SECREF20., a BERT bi-ranker
- **Human reference 2** — Kvmemnn, Feed Yourself, Poly-encoder, BERT bi-ranker

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on Persona-Chat. | Poly-encoder, Feed Yourself, and Kvmemnn (key-value memory network). |
| 2000 | Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on Persona-Chat. | Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on the Persona-Chat dataset. |
| 4000 | Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on Persona-Chat. | Kvmemnn, Feed Yourself, Poly-encoder, and a BERT bi-ranker baseline trained on the Persona-Chat dataset. |

## Q143

**What dataset was used?**

[Findings of the NLP4IF-2019 Shared Task on Fine-Grained Propaganda Detection](https://arxiv.org/pdf/1910.09982) · [arXiv](https://arxiv.org/abs/1910.09982)

- **Human reference 1** — news articles in free-text format
- **Human reference 2** — collected from 36 propagandist and 12 non-propagandist news outlets and then annotated by professional annotators

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 1M news dataset and Wikipedia. | The NLP4IF-2019 Fine-Grained Propaganda Detection shared-task dataset/corpus of news articles, with sentence-level propaganda labels and fragment-level annotations for 18 propaganda techniques. |
| 2000 | A corpus of news articles annotated for propaganda techniques: 350 training, 61 development, and 86 test articles (16,965, 2,235, and 3,526 sentences, respectively). | News articles in free-text format collected from 36 propagandist and 12 non-propagandist news outlets, annotated by professional annotators. The shared-task corpus contained 350 training, 61 development, and 86 test articles. |
| 4000 | News articles in free-text format collected from 36 propagandist and 12 non-propagandist news outlets, annotated by professional annotators with 18 propaganda techniques at the fragment level. The shared-task corpus comprised 350 training, 61 development, and 86 test articles. | News articles in free-text format collected from 36 propagandist and 12 non-propagandist news outlets, annotated by professional annotators for 18 propaganda techniques at the fragment level. The shared-task corpus comprised 350 training, 61 development, and 86 test articles (16,965, 2,235, and 3,526 sentences, respectively). |

## Q144

**What evidence do the authors present that the model can capture some biases in data annotation and collection?**

[A BERT-Based Transfer Learning Approach for Hate Speech Detection in Online Social Media](https://arxiv.org/pdf/1910.12574) · [arXiv](https://arxiv.org/abs/1910.12574)

- **Human reference 1** — The authors showed few tweets where neither and implicit hatred content exist but the model was able to discriminate

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The authors report that on the Davidson dataset, their model identifies misclassifications linked to dataset biases from keyword-based sampling, oversampling of African American Vernacular English and U.S.-specific tweets, and annotation of disrespectful words as hate or offensive without social context. They note examples where slurs used in everyday communication were neither hate nor offensive, and examples where the model discriminated neither from implicit hatred content. They attribute this to BERT’s pretrained general knowledge from non-purposefully hateful or offensive text, enabling contextual differentiation despite biased data. | Manual inspection found tweets with slurs or offensive words that annotators labeled hate/offensive despite lacking social-context consideration (speaker identity, dialect, geolocation); the model classified some of these as neither or implicit hatred appropriately. The authors attribute this to BERT’s pre-trained general knowledge from normal corpora, which allowed it to distinguish hate from offensive content despite collection biases, including oversampling of African American Vernacular English and US-specific slurs in the Davidson dataset. |
| 2000 | The model’s misclassifications highlighted dataset biases, particularly in the Davidson dataset: tweets in African American Vernacular English and from the United States were oversampled, including terms such as “nigga,” “faggot,” “coon,” and “queer.” Annotators often labeled tweets containing such words as hate or offensive without considering speakers’ identity, dialect, geolocation, or social context, although some were harmless or neither. The BERT-based classifier distinguished some tweets with neither or implicit hateful content, suggesting that its general pre-training enabled it to recognize contextual distinctions despite annotation and collection biases. | The authors report that manual inspection found many apparent errors stemmed from biased data collection and annotation rather than the classifier. In the Davidson dataset, tweets containing AAVE-associated slurs and geographically U.S.-specific language were oversampled, and annotators often labeled disrespectful words as hate or offensive without considering speaker identity, dialect, or social context. They found examples where tweets with slurs were actually neither hate nor offensive in context, while the BERT model correctly distinguished neither and implicit-hatred content. They attribute this to BERT’s pre-trained general knowledge from normal text, which helped it recognize that many items labeled hate were contextually closer to offensive language. |
| 4000 | Manual inspection found many apparent errors stemmed from biased keyword-based data collection and annotation rules rather than the classifier. In the Davidson dataset, tweets containing African American Vernacular English and terms such as “nigga,” “faggot,” “coon,” or “queer” were oversampled and often annotated as hate or offensive without considering speakers’ identity, dialect, geolocation, or social context. The model classified some such tweets as neither or non-hateful, while distinguishing tweets with implicit hatred, suggesting it could expose annotation and collection biases. | The authors’ error analysis found that many apparent errors reflected dataset collection and annotation biases rather than classifier failure. In the Davidson dataset, tweets containing African American Vernacular English and slurs such as “nigga,” “faggot,” “coon,” or “queer” were oversampled due to keyword-based collection; annotators often labeled such tweets hate or offensive without considering speaker identity, dialect, geolocation, or social context. Manual inspection showed some tweets with slurs were actually neither hate nor offensive, while the BERT model correctly distinguished some neither and implicit-hatred tweets. They attribute this to BERT’s pre-trained general knowledge from normal text, which enabled context-aware distinctions despite biased labels. |

## Q145

**What new fine-tuning methods are presented?**

[A BERT-Based Transfer Learning Approach for Hate Speech Detection in Online Social Media](https://arxiv.org/pdf/1910.12574) · [arXiv](https://arxiv.org/abs/1910.12574)

- **Human reference 1** — BERT based fine-tuning, Insert nonlinear layers, Insert Bi-LSTM layer, Insert CNN layer
- **Human reference 2** — BERT based fine-tuning, Insert nonlinear layers, Insert Bi-LSTM layer, Insert CNN layer

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Four BERTbase fine-tuning approaches exploiting different transformer encoder layers and their syntactic and semantic information; the provided evidence does not name or describe the individual methods. | BERT-based fine-tuning; inserting two nonlinear fully connected hidden layers; inserting a Bi-LSTM layer over the latest transformer outputs; and inserting a CNN layer over concatenated outputs of all transformer encoders. |
| 2000 | BERT-based fine-tuning with a fully connected linear classifier; BERT with a nonlinear classifier; BERT with an LSTM; and BERT with a CNN combining representations from all BERT layers. | BERT fine-tuning with a \[CLS\]-based softmax classifier; adding two 768-unit Leaky ReLU hidden layers; adding a Bi-LSTM over final-encoder token outputs; and adding a CNN over concatenated outputs from all transformer encoders. |
| 4000 | BERT fine-tuning with: a linear classifier on the final \[CLS\] output; a two-hidden-layer nonlinear classifier; a Bi-LSTM over all outputs of the final transformer encoder; and a CNN over concatenated outputs of all transformer encoders. | 1. BERT-based fine-tuning: uses the final-layer \[CLS\] output (768 dimensions) with a fully connected classifier and softmax. 2. Nonlinear-layer fine-tuning: replaces the simple classifier with two 768-unit hidden layers using Leaky ReLU (negative slope 0.01), followed by softmax. 3. Bi-LSTM fine-tuning: feeds all outputs of the final transformer encoder to a bidirectional LSTM; its final hidden state is classified by a fully connected softmax layer. 4. CNN fine-tuning: concatenates outputs from all transformer encoders, applies convolution with a (3, 768) window and max pooling for each encoder, then classifies the concatenated vector using a fully connected softmax layer. |

## Q146

**What off-the-shelf reward learning algorithm from RL for joint data manipulation learning and model training is adapted?**

[Learning Data Manipulation for Augmentation and Weighting](https://arxiv.org/pdf/1910.12795) · [arXiv](https://arxiv.org/abs/1910.12795)

- **Human reference 1** — BIBREF7
- **Human reference 2** — reward learning algorithm BIBREF7

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Gradient-based reward learning. |
| 2000 | A gradient-based reward learning algorithm. | Gradient-based reward learning. |
| 4000 | Gradient-based reward learning. | Gradient-based intrinsic reward learning, which optimizes reward parameters by backpropagating validation/extrinsic-reward gradients through the policy/model update. |

## Q147

**How big are improvements of small-scale unbalanced datasets when sentence representation is enhanced with topic information?**

[A Neural Topic-Attention Model for Medical Term Abbreviation Disambiguation](https://arxiv.org/pdf/1910.14076) · [arXiv](https://arxiv.org/abs/1910.14076)

- **Human reference 1** — 7.36% on accuracy and 9.69% on F1 score
- **Human reference 2** — it has 0.024 improvement in accuracy comparing to ELMO Only and 0.006 improvement in F1 score comparing to ELMO Only too

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Accuracy increased by 12.27% and F1 score by 14.86% with ELMo+Topic. | Improves performance by a large margin; no numerical improvement is reported. |
| 2000 | Accuracy improved by 7.36% and F1 score by 9.69% over the base model when topic information was added. | 7.36% improvement in accuracy and 9.69% improvement in F1 score compared with the base model. |
| 4000 | 7.36% accuracy and 9.69% F1 improvement over the base model with topic information alone; 12.27% accuracy and 14.86% F1 with ELMo plus topic information. | 7.36% improvement in accuracy and 9.69% in F1 score versus the base model. |

## Q148

**How big is dataset for testing?**

[A Neural Topic-Attention Model for Medical Term Abbreviation Disambiguation](https://arxiv.org/pdf/1910.14076) · [arXiv](https://arxiv.org/abs/1910.14076)

- **Human reference 1** — 30 terms, each term-sanse pair has around 15 samples for testing

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Each term-sense pair has 11–15 test samples (average 14.56; median 15). | Balanced test set for 30 randomly selected terms, with an average of 14.56 samples per term-sense pair (median 15; around 15 each). |
| 2000 | Balanced test set of 30 randomly selected abbreviation terms; each term-sense pair has around 15 test samples (at least 11 and up to 15), averaging 14.56 samples per pair with a median of 15. | Balanced test set: 30 abbreviation terms, with 93 term-sense pairs averaging 14.56 samples per pair (median 15; around 15 each), totaling approximately 1,354 samples. |
| 4000 | The balanced testing dataset contains around 15 samples per term-sense pair (mean 14.56; median 15) across a random selection of 30 abbreviation terms. | Balanced test set for 30 abbreviation terms and 93 term-sense pairs, with 1,354 samples total (14.56 samples per pair on average; median 15; approximately 15 per pair). |

## Q149

**What is meant by closed test setting?**

[Attention Is All You Need for Chinese Word Segmentation](https://arxiv.org/pdf/1910.14537) · [arXiv](https://arxiv.org/abs/1910.14537)

- **Human reference 1** — closed test limits all the data for learning should not be beyond the given training set, while open test does not take this limitation
- **Human reference 2** — closed test limits all the data for learning should not be beyond the given training set

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | All data used for learning must be limited to the given training set; no external resources are allowed. | All data used for learning must be limited to the given training set; external data are not allowed. |
| 2000 | All data used for learning must be limited to the given training set; external resources are not allowed. | All data used for learning must come from the given training set; no external data are allowed. |
| 4000 | Closed test limits all data used for learning to the given training set; no external data or pre-trained embeddings are used. | All data used for learning must be limited to the given training set; external resources are not allowed. |

## Q150

**How does Gaussian-masked directional multi-head attention works?**

[Attention Is All You Need for Chinese Word Segmentation](https://arxiv.org/pdf/1910.14537) · [arXiv](https://arxiv.org/abs/1910.14537)

- **Human reference 1** — pays attentions to adjacent characters and casts a localness relationship between the characters as a fixed Gaussian weight assuming the weight relies on the distance between characters
- **Human reference 2** — Gaussian-masked directional attention can be described as a function to map queries and key-value pairs to the representation of input, Gaussian-masked directional attention expects to pay attention to the adjacent characters of each positions and cast the localness relationship between characters as a fix Gaussian weight for attention, Gaussian weight only relys on the distance between characters

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It applies a fixed Gaussian weight matrix based on inter-character distance to self-attention scores via a Hadamard product with \\(QK^T\\). The weight is 1 at distance 0 and decreases as distance increases, strengthening attention to adjacent characters and weakening long-distance relationships. Directional encoders additionally use triangular masks: forward attention attends to preceding/current positions, while backward attention attends to subsequent/current positions. Multiple attention heads capture representations from different dimensions and directional positions. | It computes a fixed Gaussian weight matrix based only on inter-character distance: weight is 1 at distance 0 and decreases as distance increases, controlled by Gaussian standard deviation σ. This matrix is combined by Hadamard product with the QKᵀ attention-score matrix, strengthening attention to adjacent characters and weakening long-distance relationships. Directional forward and backward encoders additionally apply lower- and upper-triangular masks, respectively, so each attends only to prior or subsequent positions. Multi-head projections of queries, keys, and values then capture these Gaussian-masked directional relations across different representation dimensions. |
| 2000 | It applies a fixed Gaussian weight matrix based on character distance to self-attention scores via a Hadamard product, so adjacent characters receive larger attention weights and long-distance relationships are weakened. Directional triangular masks constrain forward attention to preceding/current characters and backward attention to succeeding/current characters. Multi-head projections of queries, keys, and values capture information from different subspaces; forward and backward encoders capture directional information, while a parallel central encoder captures global sentence information. | It applies a fixed Gaussian weight based on character distance to self-attention scores, so adjacent characters receive larger attention weights and distant characters weaker ones. The Gaussian weight is 1 at zero distance and decreases as distance increases. This Gaussian matrix is combined with the query–key score matrix by a Hadamard product. Directionality is imposed with triangular masks: the forward encoder attends to current and preceding characters, while the backward encoder attends to current and following characters. Multi-head attention then captures such Gaussian-masked directional information from different representation dimensions. |
| 4000 | It applies a fixed Gaussian weight matrix based on character distance to the query–key score matrix via Hadamard product, giving adjacent characters larger attention weights and weakening long-distance relationships. Directional triangular masks restrict forward attention to preceding/current characters and backward attention to succeeding/current characters. Multiple heads use separate query, key, and value projections to capture information from different subspaces. | It applies a fixed Gaussian weight based on character distance to the query–key score matrix via a Hadamard product, so adjacent characters receive larger attention weights and distant characters weaker weights. Directional triangular masks constrain forward attention to previous/current characters and backward attention to current/following characters. Multi-head attention performs this Gaussian-masked directional attention in multiple subspaces, and forward, backward, and central encoders capture directional and global sentence information. |

## Q151

**What data sources do they use for creating their dataset?**

[Adversarial NLI: A New Benchmark for Natural Language Understanding](https://arxiv.org/pdf/1910.14599) · [arXiv](https://arxiv.org/abs/1910.14599)

- **Human reference 1** — Wikipedia (of 250-600 characters) from the manually curated HotpotQA training set, Manually Annotated Sub-Corpus (MASC) of the Open American National Corpus), RTE5
- **Human reference 2** — Wikipedia (of 250-600 characters) from the manually curated HotpotQA training set, formal spoken text (excerpted from court and presidential debate transcripts in the Manually Annotated Sub-Corpus (MASC) of the Open American National Corpus), causal or procedural text, which describes sequences of events or actions, extracted from WikiHow, annotations using the longer contexts present in the GLUE RTE training data, which came from the RTE5 dataset

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Wikipedia (via HotpotQA), news from Common Crawl, fiction texts, formal spoken text from MASC court and presidential-debate transcripts, causal/procedural text from WikiHow, and longer contexts from GLUE RTE training data originating from RTE5. | Wikipedia; News from Common Crawl; fiction from published fiction sources; formal spoken text from court and presidential debate transcripts in MASC/Open American National Corpus; causal/procedural text from WikiHow; and longer contexts from GLUE RTE training data originating from RTE5. |
| 2000 | Wikipedia/HotpotQA, Common Crawl news, fiction texts, formal spoken text from MASC court and presidential debate transcripts, WikiHow procedural/causal text, and longer contexts from GLUE RTE training data (RTE5). | Round 1 and 2 contexts were drawn from Wikipedia passages in HotpotQA, either ground-truth contexts or TF-IDF-retrieved passages. Round 3 used Wikipedia plus news from Common Crawl, fiction, formal spoken text from MASC court and presidential-debate transcripts, procedural/causal text from WikiHow, and longer contexts from GLUE RTE training data originating from RTE5. |
| 4000 | Wikipedia/HotpotQA; Common Crawl news; fiction texts; court and presidential debate transcripts from MASC; WikiHow procedural/causal text; and longer contexts from the GLUE RTE training data (RTE5). | Wikipedia (via HotpotQA) in all rounds; Round 3 additionally used Common Crawl news, fiction sources, court and presidential debate transcripts from MASC, WikiHow procedural/causal text, and longer contexts from GLUE RTE training data originating from RTE5. |

## Q152

**Are the experts comparable to real-world users?**

[Question Answering for Privacy Policies: Combining Computational and Legal Perspectives](https://arxiv.org/pdf/1911.00841) · [arXiv](https://arxiv.org/abs/1911.00841)

- **Human reference 1** — No

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | No | No |

## Q153

**Are the answers double (and not triple) annotated?**

[Question Answering for Privacy Policies: Combining Computational and Legal Perspectives](https://arxiv.org/pdf/1911.00841) · [arXiv](https://arxiv.org/abs/1911.00841)

- **Human reference 1** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Yes |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Yes | Yes |

## Q154

**How did they obtain the OSG dataset?**

[Affective Behaviour Analysis of On-line User Interactions: Are On-line Support Groups more Therapeutic than Twitter?](https://arxiv.org/pdf/1911.01371) · [arXiv](https://arxiv.org/abs/1911.01371)

- **Human reference 1** — crawling and pre-processing an OSG web forum
- **Human reference 2** — data has been developed by crawling and pre-processing an OSG web forum

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They obtained it by crawling and pre-processing an OSG web forum. | They obtained it by crawling and pre-processing an online support-group web forum. |
| 2000 | They obtained the OSG dataset by crawling and pre-processing an online support group web forum, then de-duplicating conversations that belonged to multiple groups. | They crawled and pre-processed an online support-group web forum, then de-duplicated conversations that belonged to multiple groups. |
| 4000 | They crawled and pre-processed an OSG web forum, then de-duplicated conversations that belonged to multiple groups and extracted conversation threads from the multi-threaded data. | They crawled and pre-processed an online support-group web forum, then de-duplicated conversations that belonged to multiple groups. |

## Q155

**How large is the Twitter dataset?**

[Affective Behaviour Analysis of On-line User Interactions: Are On-line Support Groups more Therapeutic than Twitter?](https://arxiv.org/pdf/1911.01371) · [arXiv](https://arxiv.org/abs/1911.01371)

- **Human reference 1** — 1,873 Twitter conversation threads, roughly 14k tweets
- **Human reference 2** — 1,873 Twitter conversation threads, roughly 14k tweets

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 1,873 Twitter conversation threads, roughly 14k tweets. | 1,873 Twitter conversation threads, roughly 14k tweets. |
| 2000 | 1,873 conversation threads, roughly 14k tweets. | 1,873 Twitter conversation threads, roughly 14,000 tweets. |
| 4000 | 1,873 Twitter conversation threads, comprising roughly 14,000 tweets. | 1,873 Twitter conversation threads, comprising roughly 14,000 tweets. |

## Q156

**What are method's improvements of F1 w.r.t. baseline BERT tagger for Chinese POS datasets?**

[Dice Loss for Data-imbalanced NLP Tasks](https://arxiv.org/pdf/1911.02855) · [arXiv](https://arxiv.org/abs/1911.02855)

- **Human reference 1** — +1.86 in terms of F1 score on CTB5, +1.80 on CTB6, +2.19 on UD1.4
- **Human reference 2** — +1.86

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. |
| 2000 | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. |
| 4000 | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. | CTB5: +1.86 F1; CTB6: +1.80 F1; UD1.4: +2.19 F1. |

## Q157

**What are method's improvements of F1 for NER task for English and Chinese datasets?**

[Dice Loss for Data-imbalanced NLP Tasks](https://arxiv.org/pdf/1911.02855) · [arXiv](https://arxiv.org/abs/1911.02855)

- **Human reference 1** — English datasets including CoNLL2003 and OntoNotes5.0, our proposed method outperforms BERT-MRCBIBREF38 by +0.29 and +0.96 respectively, Chinese datasets, achieving F1 improvements by +0.97 and +2.36 on MSRA and OntoNotes4.0, respectively
- **Human reference 2** — For English datasets including CoNLL2003 and OntoNotes5.0, our proposed method outperforms BERT-MRCBIBREF38 by +0.29 and +0.96 respectively., huge performance boosts on Chinese datasets, achieving F1 improvements by +0.97 and +2.36 on MSRA and OntoNotes4.0, respectively

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | English: +0.29 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. | English: +0.29 F1 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. |
| 2000 | English: +0.29 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. | English: +0.29 F1 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. |
| 4000 | English: +0.29 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. | English: +0.29 F1 on CoNLL2003 and +0.96 on OntoNotes5.0. Chinese: +0.97 on MSRA and +2.36 on OntoNotes4.0. |

## Q158

**How larger are the training sets of these versions of ELMo compared to the previous ones?**

[High Quality ELMo Embeddings for Seven Less-Resourced Languages](https://arxiv.org/pdf/1911.10049) · [arXiv](https://arxiv.org/abs/1911.10049)

- **Human reference 1** — By 14 times.
- **Human reference 2** — up to 1.95 times larger

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The new ELMo models used a few hundred million tokens (e.g., Latvian 270–280 million) versus 20 million tokens for ELMoForManyLangs—about 13.5–14 times larger for Latvian. | The previous ELMoForManyLangs models used 20 million words; the Latvian full-corpus model used about 280 million tokens, approximately 14 times larger. |
| 2000 | The new ELMo models used much larger corpora: Latvian EMBEDDIA used 270–280 million tokens versus 20 million tokens for ELMoForManyLangs, about 13.5–14 times larger. | The new ELMo models were trained on much larger corpora; for Latvian, about 280 million tokens versus 20 million words for the previous ELMoForManyLangs model—approximately 14 times larger. |
| 4000 | The new ELMo models were trained on much larger corpora; for Latvian, 270–280 million tokens versus 20 million tokens for ELMoForManyLangs—about 13.5–14× larger. | The new ELMo models were trained on much larger corpora; for Latvian, 270 million tokens versus 20 million tokens for ELMoForManyLangs, i.e. 13.5 times larger. |

## Q159

**Which real-world datasets are used?**

[A Human-AI Loop Approach for Joint Keyword Discovery and Expectation Estimation in Micropost Event Detection](https://arxiv.org/pdf/1912.00667) · [arXiv](https://arxiv.org/abs/1912.00667)

- **Human reference 1** — Tweets related to CyberAttack and tweets related to PoliticianDeath
- **Human reference 2** — cyber security (CyberAttack), death of politicians (PoliticianDeath)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CyberAttack and PoliticianDeath Twitter micropost datasets. | Unanswerable |
| 2000 | CyberAttack and PoliticianDeath Twitter micropost datasets. | CyberAttack and PoliticianDeath. |
| 4000 | CyberAttack and PoliticianDeath Twitter micropost datasets. | CyberAttack and PoliticianDeath Twitter micropost datasets. |

## Q160

**What type of classifiers are used?**

[A Human-AI Loop Approach for Joint Keyword Discovery and Expectation Estimation in Micropost Event Detection](https://arxiv.org/pdf/1912.00667) · [arXiv](https://arxiv.org/abs/1912.00667)

- **Human reference 1** — probabilistic model
- **Human reference 2** — Logistic Regression, Multilayer Perceptron

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Logistic regression and a multilayer perceptron (simple feedforward neural network). | Statistical machine learning models. |
| 2000 | Logistic regression and multilayer perceptron (MLP) classifiers. | Discriminative machine-learning models, including deep neural networks, for binary classification of microposts as event-related or non-event-related. |
| 4000 | Logistic Regression (LR) and Multilayer Perceptron (MLP) classifiers. | Logistic Regression and Multilayer Perceptron classifiers. |

## Q161

**What is a normal reading paradigm?**

[ZuCo 2.0: A Dataset of Physiological Recordings During Natural Reading and Annotation](https://arxiv.org/pdf/1912.00903) · [arXiv](https://arxiv.org/abs/1912.00903)

- **Human reference 1** — read the sentences normally without any special instructions
- **Human reference 2** — participants were instructed to read the sentences naturally, without any specific task other than comprehension

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A reading task in which participants read sentences naturally at their own pace, without searching for or annotating a specific semantic relation. | A task in which participants read sentences naturally for comprehension, without specific instructions; 12% of randomly selected sentences were followed by three-option comprehension questions. |
| 2000 | A reading condition in which participants read sentences naturally at their own pace, without the task of identifying a specific semantic relation. | A reading task in which participants read sentences naturally for comprehension, without a specific task or special instructions; 12% of randomly selected sentences were followed by three-option comprehension questions. |
| 4000 | Participants read sentences naturally for comprehension, without a specific task; 12% of randomly selected sentences were followed by a three-option content question. | Participants read sentences naturally for comprehension, with no specific task or special instructions; 12% of randomly selected sentences were followed by a three-option comprehension question. |

## Q162

**what language pairs are explored?**

[Cross-lingual Pre-training Based Transfer for Zero-shot Neural Machine Translation](https://arxiv.org/pdf/1912.01214) · [arXiv](https://arxiv.org/abs/1912.01214)

- **Human reference 1** — De-En, En-Fr, Fr-En, En-Es, Ro-En, En-De, Ar-En, En-Ru
- **Human reference 2** — French-English-Spanish (Fr-En-Es), German-English-French (De-En-Fr) and Romanian-English-German (Ro-En-De), Arabic (Ar), Spanish (Es), and Russian (Ru), and mutual translation between themselves constitutes six zero-shot translation

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Fr→Es, De→Fr, Ro→De; and MultiUN with English as pivot and Arabic, Spanish, and Russian, evaluating Ar↔Es, Ar↔Ru, and Es↔Ru. | Source–pivot parallel language pairs; the specific languages are not provided. |
| 2000 | French-English-Spanish, German-English-French, Romanian-English-German, and MultiUN English-Arabic, English-Spanish, and English-Russian; zero-shot directions include Arabic, Spanish, and Russian mutual translation. | source↔pivot, pivot↔target, and zero-shot source→target language pairs; Arabic→Spanish is given as an example, with English as the pivot. |
| 4000 | Europarl: Fr→Es, De→Fr, and Ro→De, with English as pivot (Fr-En-Es, De-En-Fr, Ro-En-De). MultiUN: Arabic, Spanish, and Russian zero-shot directions via English pivot: Ar↔Es, Ar↔Ru, and Es↔Ru. | French-English-Spanish, German-English-French, Romanian-English-German, and MultiUN with English as pivot and Arabic, Spanish, and Russian as the other languages. |

## Q163

**what are the pivot-based baselines?**

[Cross-lingual Pre-training Based Transfer for Zero-shot Neural Machine Translation](https://arxiv.org/pdf/1912.01214) · [arXiv](https://arxiv.org/abs/1912.01214)

- **Human reference 1** — pivoting, pivoting\$\_{\\rm m}\$
- **Human reference 2** — firstly translates a source language into the pivot language which is later translated to the target language

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Pivoting and pivot-synthetic. | Traditional transfer learning, pivot-based method, and multilingual NMT. |
| 2000 | Pivoting and pivot-synthetic. | Traditional pivoting and pivot-synthetic. |
| 4000 | Pivoting and pivot-synthetic. | Pivoting and pivot-synthetic. |

## Q164

**What are the models used for the baseline of the three NLP tasks?**

[A Resource for Computational Experiments on Mapudungun](https://arxiv.org/pdf/1912.01772) · [arXiv](https://arxiv.org/abs/1912.01772)

- **Human reference 1** — state-of-the-art Transformer architecture, Kaldi, speech clustergen statistical speech synthesizer
- **Human reference 2** — For speech synthesis, they build a speech clustergen statistical speech synthesizer BIBREF9. For speech recognition, they use Kaldi BIBREF11. For Machine Translation, they use a Transformer architecture from BIBREF15.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Speech recognition: Kaldi, with character-to-phoneme and generated phonetic-lexicon settings. Speech synthesis: clustergen statistical speech synthesizer. Machine translation: Transformer-based neural end-to-end models. |
| 2000 | Unanswerable | Speech recognition: Kaldi ASR with either a character-to-phoneme assumption or a generated phonetic lexicon. Speech synthesis: a clustergen statistical speech synthesizer. Machine translation: neural end-to-end Transformer models. |
| 4000 | Speech recognition, speech synthesis, and Mapudungun–Spanish machine translation. The machine translation baseline used a Transformer architecture. The specific models for speech recognition and speech synthesis are not supported by the evidence. | Speech recognition: Kaldi. Speech synthesis: a clustergen statistical speech synthesizer. Machine translation: state-of-the-art Transformer architecture. |

## Q165

**what accents are present in the corpus?**

[A Multi Purpose and Large Scale Speech Corpus in Persian and English for Speaker and Speech Recognition: The Deepmine Database](https://arxiv.org/pdf/1912.03627) · [arXiv](https://arxiv.org/abs/1912.03627)

- **Human reference 1** — Unanswerable
- **Human reference 2** — Unanswerable

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | The corpus has coverage of age, gender, and accents; specific accents are not stated. |
| 2000 | The corpus has coverage of accents, but the specific accents present are not stated. | Persian and English accents; the corpus has coverage of age, gender, and accents. |
| 4000 | The corpus has good coverage of accents, but the specific accents are not identified. | The corpus has coverage of accents, but the specific accents present are not specified. |

## Q166

**What conclusions do the authors draw from their finding that the emotional appeal of ISIS and Catholic materials are similar?**

[Women in ISIS Propaganda: A Natural Language Processing Analysis of Topics and Emotions in a Comparison with Mainstream Religious Group](https://arxiv.org/pdf/1912.03804) · [arXiv](https://arxiv.org/abs/1912.03804)

- **Human reference 1** — both corpuses used words that aim to inspire readers while avoiding fear, actual words that lead to these effects are very different in the two contexts, our findings indicate that, using proper methods, automated analysis of large bodies of textual data can provide novel insight insight into extremist propaganda
- **Human reference 2** — By comparing scores for each word calculated using Depechemood dictionary and normalize emotional score for each article, they found Catholic and ISIS materials show similar scores

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They conclude that emotional appeals alone may not distinguish extremist propaganda targeted at women from mainstream religious rhetoric, underscoring the need to compare ISIS outreach with non-violent religious material to understand what makes extremist appeals distinctive. | Unanswerable |
| 2000 | Both corpora use words intended to inspire readers while avoiding fear, but the words producing these effects differ substantially between the ISIS and Catholic contexts. The authors conclude that automated analysis of large textual corpora can provide insight into extremist propaganda that may assist the counterterrorism community. | The evidence does not state any conclusions drawn from the similarity in emotional appeal. |
| 4000 | Both corpora use words intended to inspire readers while avoiding fear, but the words producing these effects differ substantially between ISIS and Catholic contexts. The authors conclude that automated analysis of textual data can provide insight into extremist propaganda that may assist the counterterrorism community. | Both corpora primarily used words likely to inspire readers while avoiding fear, although the specific words differed substantially. The authors conclude that automated text analysis can reveal similarities and differences in extremist and mainstream religious appeals to women and provide insight useful to counterterrorism. |

## Q167

**What is the baseline?**

[Medication Regimen Extraction From Clinical Conversations](https://arxiv.org/pdf/1912.04961) · [arXiv](https://arxiv.org/abs/1912.04961)

- **Human reference 1** — QA PGNet, Multi-decoder QA PGNet with lookup table embedding
- **Human reference 2** — QA PGNet and Multi-decoder QA PGNet

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | QA PGNet and Multi-decoder QA PGNet with lookup table embeddings; naive baselines were Nearest Number for dosage and Random Top-3 for frequency. | The baseline dosage and frequency extraction ROUGE-1 F1 scores were 54.28 and 37.13, respectively. |
| 2000 | QA PGNet and Multi-decoder QA PGNet with lookup-table embeddings. Naive baselines were Nearest Number for dosage and Random Top-3 for frequency. | QA pointer-generator network and multi-decoder QA pointer-generator network with lookup-table embeddings learned from scratch. |
| 4000 | QA PGNet and Multi-decoder QA PGNet with lookup-table embeddings; naive baselines were Nearest Number for dosage and Random Top-3 for frequency. | QA PGNet and Multi-decoder QA PGNet with lookup-table embeddings learned from scratch. Naive baselines were Nearest Number for dosage and Random Top-3 ({none, daily, twice a day}) for frequency. |

## Q168

**what were their performance results?**

[Extracting clinical concepts from user queries](https://arxiv.org/pdf/1912.06262) · [arXiv](https://arxiv.org/abs/1912.06262)

- **Human reference 1** — the hybrid NER model achieved a F1 score of \$0.995\$ on synthesized queries and \$0.948\$ on clinical notes while the i2b2 NER model achieved a F1 score of \$0.441\$ on synthesized queries and \$0.927\$ on clinical notes
- **Human reference 2** — hybrid NER model achieved a F1 score of \$0.995\$ on synthesized queries and \$0.948\$ on clinical notes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | The hybrid NER model achieved micro-F1 scores of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved 0.441 on synthesized queries and 0.927 on clinical notes. | The hybrid NER model achieved F1 scores of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved F1 scores of 0.441 on synthesized queries and 0.927 on clinical notes. |
| 2000 | The hybrid NER model achieved micro-F1 scores of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved 0.441 on synthesized queries and 0.927 on clinical notes. | The hybrid NER model achieved F1 scores of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved F1 scores of 0.441 on synthesized queries and 0.927 on clinical notes. |
| 4000 | The hybrid NER model achieved micro-F1 of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved 0.441 on synthesized queries and 0.927 on clinical notes. | The hybrid NER model achieved F1 scores of 0.995 on synthesized queries and 0.948 on clinical notes. The i2b2 NER model achieved 0.441 on synthesized queries and 0.927 on clinical notes. Final retrieval results were not quantitatively evaluated for recall or precision because no ground truth was available. |

## Q169

**How is diversity measured?**

[Going Beneath the Surface: Evaluating Image Captioning for Grammaticality, Truthfulness and Diversity](https://arxiv.org/pdf/1912.08960) · [arXiv](https://arxiv.org/abs/1912.08960)

- **Human reference 1** — diversity score as the ratio of observed number versus optimal number
- **Human reference 2** — we look at language constructions used and compute the corresponding diversity score as the ratio of observed number versus optimal number

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Diversity is measured at the sentence level using reduced caption representations based on whether objects are described by shape, color, or color–shape combinations. The diversity score is the ratio of the number of observed language constructions to the optimal number, with sampled ground-truth test captions used as a proxy for optimal diversity. | Diversity is measured at the sentence level as the ratio of the observed number of language constructions in model outputs to the optimal number, approximated by the sampled ground-truth captions for the test images. Language constructions are reduced caption representations indicating whether an object is described by shape, color, or a color–shape combination. |
| 2000 | Diversity is measured at the sentence level using reduced language constructions that record whether an object is described by shape, color, or a color-shape combination. The diversity score is the ratio of the number of observed constructions in model outputs to the optimal number, approximated by sampled ground-truth test captions. | Diversity is measured at the sentence level as the ratio of the number of observed language constructions in model outputs to the optimal number in sampled ground-truth test captions. Constructions are reduced caption representations indicating whether an object is described by shape, color, or a color–shape combination. |
| 4000 | Diversity is measured at the sentence level using reduced caption representations that record whether an object is described by shape, color, or a color–shape combination. The diversity score is the ratio of the number of observed language constructions in model outputs to the optimal number, approximated by randomly sampled ground-truth reference captions for the test images. | Diversity is measured at the sentence level as the ratio of the number of observed language constructions in model outputs to the optimal number, proxied by sampled ground-truth test captions. Constructions are reduced caption representations recording whether an object is described by shape, color, or a color–shape combination. |

## Q170

**Are the images from a specific domain?**

[Going Beneath the Surface: Evaluating Image Captioning for Grammaticality, Truthfulness and Diversity](https://arxiv.org/pdf/1912.08960) · [arXiv](https://arxiv.org/abs/1912.08960)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes, they are synthetic abstract colored shapes generated within the ShapeWorld framework. | Yes. They are synthetic images from the ShapeWorldICE diagnostic benchmark. |
| 2000 | Yes | Yes. They are synthetic abstract-shape images from the ShapeWorldICE benchmark. |
| 4000 | Yes. They are synthetic ShapeWorld images of abstract colored shapes. | Yes, synthetic abstract colored shapes. |

## Q171

**Which qualitative metric are used for evaluation?**

[A Hierarchical Model for Data-to-Text Generation](https://arxiv.org/pdf/1912.10011) · [arXiv](https://arxiv.org/abs/1912.10011)

- **Human reference 1** — Relation Generation (RG) , Content Selection (CS), Content Ordering (CO)
- **Human reference 2** — Relation Generation (RG), Content Selection (CS), Content Ordering (CO)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). | Information extraction-oriented metrics: Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). |
| 2000 | Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). | Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). |
| 4000 | Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). | Relation Generation (RG), Content Selection (CS), and Content Ordering (CO). |

## Q172

**Do they focus on Reading Comprehension or multiple choice question answering?**

[What Does My QA Model Know? Devising Controlled Probes using Expert Knowledge](https://arxiv.org/pdf/1912.13337) · [arXiv](https://arxiv.org/abs/1912.13337)

- **Human reference 1** — MULTIPLE CHOICE QUESTION ANSWERING
- **Human reference 2** — multiple-choice

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | multiple choice question answering | multiple choice question answering |
| 2000 | multiple choice question answering | multiple choice question answering |
| 4000 | multiple choice question answering | multiple choice question answering |

## Q173

**After how many hops does accuracy decrease?**

[What Does My QA Model Know? Devising Controlled Probes using Expert Knowledge](https://arxiv.org/pdf/1912.13337) · [arXiv](https://arxiv.org/abs/1912.13337)

- **Human reference 1** — 1-hop links to 2-hops
- **Human reference 2** — one additional hop

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Accuracy degrades as the number of hops increases, e.g., from 1 to 4 hops. | As the number of hops k increases. |
| 2000 | Accuracy decreases as the number of hops increases; the example reports a decline from 47% at 1 hop to 15% at 4 hops. | From 1 to 4 hops. |
| 4000 | Accuracy decreases as the number of hops increases; for hyponym reasoning with sister distractors, it drops from 47% at 1 hop to 15% at 4 hops. | From 1 to 2 hops; hyponym-probe accuracy decreases by 8–15%. |

## Q174

**Which hand-crafted features are combined with word2vec?**

[Generating Word and Document Embeddings for Sentiment Analysis](https://arxiv.org/pdf/2001.01269) · [arXiv](https://arxiv.org/abs/2001.01269)

- **Human reference 1** — three hand-crafted polarity scores, which are minimum, mean, and maximum polarity scores
- **Human reference 2** — polarity scores, which are minimum, mean, and maximum polarity scores, from each review

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Minimum, mean, and maximum polarity scores of the reviews. | Minimum, mean, and maximum polarity scores of the reviews. |
| 2000 | Minimum, mean, and maximum polarity scores of the reviews (“3 feats”); supervised scores extracted on a review basis, including supervised 4-scores. | Minimum, mean, and maximum polarity scores of the reviews (the “3 feats” features). |
| 4000 | Minimum, mean, and maximum polarity scores of the reviews. | Minimum, mean, and maximum polarity scores of each review. |

## Q175

**What word-based and dictionary-based feature are used?**

[Generating Word and Document Embeddings for Sentiment Analysis](https://arxiv.org/pdf/2001.01269) · [arXiv](https://arxiv.org/abs/2001.01269)

- **Human reference 1** — generate word embeddings specific to a domain, TDK (Türk Dil Kurumu - “Turkish Language Institution”) dictionary to obtain word polarities

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Word2vec embeddings and dictionary-based word embeddings derived from a sentiment lexicon (SentiWordNet for English). | Corpus-based word embeddings capture domain-specific, semantic, and syntactic characteristics; dictionary-based features are boolean vectors of words occurring in each word’s TDK dictionary definition, polarity-weighted using supervised scores (+1 for positive and −1 for negative words) and reduced with SVD. |
| 2000 | Word-based features are the supervised 4-scores: self polarity, and the minimum, maximum, and average polarity scores of words in the target word’s contexts. The dictionary-based feature captures general semantic characteristics using a dictionary approach; for English corpora, it uses the SentiWordNet lexicon. | Word-based features are 200-dimensional corpus-based embeddings from cooccurrence matrices reduced by PCA/SVD or fuzzy c-means clustering, plus supervised polarity-score features. Dictionary-based features are boolean vectors indicating words occurring in TDK dictionary definitions, polarity-weighted using supervised scores (+1 for positive and −1 for negative), with SVD reduction to 200 dimensions. |
| 4000 | Word-based features are four supervised polarity scores for each word: self, minimum, maximum, and average context polarity. The dictionary-based feature uses word polarities derived from the TDK Turkish dictionary. | Word-based features are corpus co-occurrence embeddings reduced to 200 dimensions using PCA or SVD (PPMI, using the U matrix), with clustering-based representations also explored. Dictionary-based features are Boolean vectors indicating whether words occur in each corpus word’s TDK dictionary definition, polarity-weighted using supervised raw scores or +1/−1 polarity labels, and reduced with SVD to 200 dimensions. |

## Q176

**Do they use off-the-shelf NLP systems to build their assitant?**

[Multipurpose Intelligent Process Automation via Conversational Assistant](https://arxiv.org/pdf/2001.02284) · [arXiv](https://arxiv.org/abs/2001.02284)

- **Human reference 1** — No
- **Human reference 2** — No

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Unanswerable |
| 2000 | Yes | No |
| 4000 | No | No |

## Q177

**What datasets do they use?**

[Elephant in the Room: An Evaluation Framework for Assessing Adversarial Examples in NLP](https://arxiv.org/pdf/2001.07820) · [arXiv](https://arxiv.org/abs/2001.07820)

- **Human reference 1** — three datasets based on IMDB reviews and Yelp reviews
- **Human reference 2** — 1 IMDB dataset and 2 Yelp datasets

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | imdb400, yelp50, and yelp200, constructed from binarised IMDB and Yelp reviews. imdb400 contains reviews with at most 400 tokens; yelp50 and yelp200 contain Yelp reviews with at most 50 and 200 tokens, respectively. | imdb400, yelp50, and yelp200, constructed from binarised IMDB movie reviews and Yelp restaurant reviews. imdb400 retains reviews of at most 400 tokens; yelp50 and yelp200 retain Yelp reviews of at most 50 and 200 tokens, respectively. |
| 2000 | imdb400, yelp50, and yelp200, constructed from binarised IMDB and Yelp reviews. imdb400 contains reviews of at most 400 tokens; yelp50 and yelp200 contain reviews of at most 50 and 200 tokens, respectively. | imdb400, yelp50, and yelp200, constructed from binarised IMDB movie reviews and Yelp restaurant reviews. imdb400 retains reviews of at most 400 tokens; yelp50 and yelp200 retain reviews of at most 50 and 200 tokens, respectively. |
| 4000 | imdb400 (binarised IMDB reviews, ≤400 tokens), yelp50 (binarised Yelp reviews, ≤50 tokens), and yelp200 (binarised Yelp reviews, ≤200 tokens). | imdb400 (binarised IMDB reviews, ≤400 tokens), yelp50 (binarised Yelp reviews, ≤50 tokens), and yelp200 (binarised Yelp reviews, ≤200 tokens). |

## Q178

**What are the benchmark attacking methods?**

[Elephant in the Room: An Evaluation Framework for Assessing Adversarial Examples in NLP](https://arxiv.org/pdf/2001.07820) · [arXiv](https://arxiv.org/abs/2001.07820)

- **Human reference 1** — FGM, FGVM, DeepFool BIBREF5, HotFlip BIBREF3) and TYC BIBREF4
- **Human reference 2** — FGM, FGVM, DeepFool, HotFlip, TYC

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | FGM, FGVM, DeepFool, HotFlip, and TYC. | FGM, FGVM, DeepFool, HotFlip, and TYC. |
| 2000 | FGM, FGVM, DeepFool, HotFlip, and TYC. | FGM, FGVM, DeepFool, HotFlip, and TYC. |
| 4000 | FGM, FGVM, DeepFool, HotFlip, and TYC. | FGM, FGVM, DeepFool, HotFlip, and TYC. |

## Q179

**On what Text-Based Games are experiments performed?**

[Exploration Based Language Learning for Text-Based Games](https://arxiv.org/pdf/2001.08868) · [arXiv](https://arxiv.org/abs/2001.08868)

- **Human reference 1** — CoinCollector , CookingWorld
- **Human reference 2** — CoinCollector, CookingWorld

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CoinCollector, CookingWorld, and Zork I. | CoinCollector and CookingWorld. |
| 2000 | CoinCollector and CookingWorld (“First TextWorld Problems” games). | CoinCollector and CookingWorld. |
| 4000 | CoinCollector and CookingWorld. | CoinCollector and CookingWorld. |

## Q180

**what surface-level features are used?**

[Arabic Diacritic Recovery Using a Feature-Rich biLSTM Model](https://arxiv.org/pdf/2002.01207) · [arXiv](https://arxiv.org/abs/2002.01207)

- **Human reference 1** — affixes, leading and trailing characters in words and stems, and the presence of words in large gazetteers of named entities

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Word surface form; head and tail (leading and trailing) character unigrams and bigrams; sukun words; and named entities. | Affixes; leading and trailing characters in words and stems; and presence of words in large named-entity gazetteers. |
| 2000 | Affixes; leading and trailing characters in words and stems; word surface forms; word and stem leading and trailing character unigrams and bigrams; sukun words; and named-entity gazetteer presence. | Affixes; leading and trailing characters in words and stems; and presence of words in large named-entity gazetteers. |
| 4000 | Affixes; leading and trailing characters in words and stems; word and stem leading/trailing character unigrams and bigrams; sukun words; and named entities. | Affixes; leading and trailing characters in words and stems; word and stem leading/trailing character unigrams and bigrams; lists of sukun words; and named-entity gazetteers. |

## Q181

**what are the previous state of the art?**

[Arabic Diacritic Recovery Using a Feature-Rich biLSTM Model](https://arxiv.org/pdf/2002.01207) · [arXiv](https://arxiv.org/abs/2002.01207)

- **Human reference 1** — Farasa, RDI
- **Human reference 2** — Farasa BIBREF31, MADAMIRA BIBREF29, RDI (Rashwan et al., 2015), MIT (Belinkow and Glass, 2015), Microsoft ATKS BIBREF28

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Farasa, MADAMIRA, RDI, MIT, and Microsoft ATKS. | Unanswerable |
| 2000 | Farasa, MADAMIRA, RDI, MIT, and Microsoft ATKS. | For MSA, previous state-of-the-art systems included Farasa (CEER 10.7%) and the RDI diacritizer (CEER 14.4%). The RDI diacritizer was also the best prior system for core-word diacritics, with the reported model improving MSA CW word error by 6%. |
| 4000 | Farasa, MADAMIRA, RDI, MIT, and Microsoft ATKS. | For MSA case-ending recovery, Farasa (CEER 10.7%) and the RDI diacritizer (CEER 14.4%) were previous state-of-the-art systems. For full MSA diacritization, the previous state of the art had 12.2% WER. |

## Q182

**What dataset did they use?**

[UNCC Biomedical Semantic Question Answering Systems. BioASQ: Task-7B, Phase-B](https://arxiv.org/pdf/2002.01984) · [arXiv](https://arxiv.org/abs/2002.01984)

- **Human reference 1** — BioASQ dataset
- **Human reference 2** — A dataset provided by BioASQ consisting of questions, gold standard documents, snippets, concepts and ideal and ideal answers.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | BioASQ data and SQuAD 2.0. | They used aggregated BioASQ training data from all training datasets through BioASQ version 5, cleaned to 530 question-answer pairs, with 495 for training and 35 for testing. |
| 2000 | BioASQ data and SQuAD 2.0. | BioASQ training data (aggregated through BioASQ version 5), with additional experiments using SQuAD 2.0. |
| 4000 | BioASQ training data (all training sets through BioASQ version 5) and SQuAD 2.0. | BioASQ training data (aggregated through BioASQ 5), SQuAD 2.0, and BioASQ test data snippets/documents. |

## Q183

**Is the template-based model realistic?**

[Abstractive Summarization for Low Resource Data using Domain Transfer and Data Synthesis](https://arxiv.org/pdf/2002.03407) · [arXiv](https://arxiv.org/abs/2002.03407)

- **Human reference 1** — Yes
- **Human reference 2** — Yes

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Unanswerable |
| 4000 | Unanswerable | Unanswerable |

## Q184

**What is the recent abstractive summarization method in this paper?**

[Abstractive Summarization for Low Resource Data using Domain Transfer and Data Synthesis](https://arxiv.org/pdf/2002.03407) · [arXiv](https://arxiv.org/abs/2002.03407)

- **Human reference 1** — pointer networks with coverage mechanism (PG-net)
- **Human reference 2** — pointer networks with coverage mechanism (PG-net)BIBREF0

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | A neural sequence-to-sequence encoder-decoder model with attention, pointer networks, coverage mechanism, and reinforcement learning. | A sequence-to-sequence encoder-decoder model with attention, pointer networks, and coverage mechanism. |
| 2000 | Pointer-generator networks with a coverage mechanism (PG-net). | Pointer-generator networks with a coverage mechanism (PG-net). |
| 4000 | Pointer networks with a coverage mechanism (PG-net). | Pointer-generator network with a coverage mechanism (PG-net). |

## Q185

**How is segmentation quality evaluated?**

[Automatic Discourse Segmentation: an evaluation in French](https://arxiv.org/pdf/2002.04095) · [arXiv](https://arxiv.org/abs/2002.04095)

- **Human reference 1** — Segmentation quality is evaluated by calculating the precision, recall, and F-score of the automatic segmentations in comparison to the segmentations made by expert annotators from the ANNODIS subcorpus.
- **Human reference 2** — we compare the Annodis segmentation with the automatically produced segmentation

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Segmentation quality is evaluated by comparing system-produced text cuts with human segmentations, using precision, recall, and F-score. Human agreement is measured bidirectionally between specialist and naive annotators on 38 common documents (13,364 words), and systems are benchmarked against the 78 specialist-annotated documents. | Segmentation quality is evaluated against the manually annotated Annodis corpus by comparing word pairs that represent segment boundaries: the last word of the first reference segment and the first word of the next, with punctuation disregarded. Word pairs are counted rather than segments because segments may be nested. |
| 2000 | Segmentation quality is evaluated by comparing automatically identified segment borders with manually annotated Annodis reference borders. Borders are represented as adjacent word pairs in reference and candidate lists; their intersection gives correctly identified borders. Precision, recall, and F-score are then computed over the test corpus. Human segmentation is also compared between specialist and naïve annotators on 38 common documents (13,364 words). | Segmentation quality is evaluated by comparing reference and automatically identified segment boundaries as word pairs: the last word of one segment and the first word of the next, with punctuation disregarded. Lists of reference pairs and candidate pairs are intersected to identify correct boundaries, and precision, recall, and F-score are calculated over the test corpus. |
| 4000 | Segmentation quality is evaluated automatically by comparing word pairs at discourse-segment boundaries between the Annodis reference segmentation and the system output. For each boundary, the last word of the left segment and first word of the right segment form a pair; precision, recall, and F-score are computed from the intersection of candidate and reference pair lists. | Segmentation quality is evaluated by comparing word pairs at segment boundaries in the automatic output with those in the manually annotated Annodis reference. Each pair consists of the last word of the left segment and the first word of the right segment, with punctuation disregarded. The intersection of reference and candidate boundary-pair lists is counted to compute precision, recall, and F-score. |

## Q186

**What datasets are used for evaluation?**

[From English To Foreign Languages: Transferring Pre-trained Language Models](https://arxiv.org/pdf/2002.07306) · [arXiv](https://arxiv.org/abs/2002.07306)

- **Human reference 1** — United Nations Parallel Corpus, IIT Bombay corpus, OpenSubtitles 2018

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | XNLI for classification and Universal Dependencies v2.4 for parsing, using en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd treebanks. | XNLI for classification and Universal Dependencies v2.4 for parsing, using en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd treebanks. |
| 2000 | XNLI for classification and Universal Dependencies v2.4 for parsing, using en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd treebanks. | XNLI for classification and Universal Dependencies v2.4 for parsing. The UD treebanks are en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd. |
| 4000 | XNLI for classification and Universal Dependencies v2.4 for dependency parsing, using en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd treebanks. | XNLI for classification and Universal Dependencies v2.4 for dependency parsing, using en\_ewt, fr\_gsd, ru\_syntagrus, ar\_padt, vi\_vtb, hi\_hdtb, and zh\_gsd treebanks. |

## Q187

**How much training data from the non-English language is used by the system?**

[From English To Foreign Languages: Transferring Pre-trained Language Models](https://arxiv.org/pdf/2002.07306) · [arXiv](https://arxiv.org/abs/2002.07306)

- **Human reference 1** — No data. Pretrained model is used.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | Unanswerable | Monolingual raw sentences from the target-language Wikipedia are used; the amount is not specified. Parallel data is used only to initialize foreign parameters in some experiments. |
| 4000 | Monolingual raw sentences extracted from the target-language Wikipedia; the amount is not specified. | Monolingual data from the target-language Wikipedia is used; the amount is not specified. |

## Q188

**What are the global network features which quantify different aspects of the sharing process?**

[A multi-layer approach to disinformation detection on Twitter](https://arxiv.org/pdf/2002.12612) · [arXiv](https://arxiv.org/abs/2002.12612)

- **Human reference 1** — Number of Strongly Connected Components (SCC), Size of the Largest Strongly Connected Component (LSCC), Number of Weakly Connected Components (WCC), Size of the Largest Weakly Connected Component (LWCC), Diameter of the Largest Weakly Connected Component (DWCC), Average Clustering Coefficient (CC), Main K-core Number (KC), Density (d)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Number of strongly connected components; size of the largest strongly connected component; number of weakly connected components; size of the largest weakly connected component; diameter of the largest weakly connected component; average clustering coefficient; network density; main K-core number; and structural virality. | Number of strongly connected components; size of the largest strongly connected component; number of weakly connected components; size of the largest weakly connected component; diameter of the largest weakly connected component; average clustering coefficient; main K-core number; density; and structural virality of the largest weakly connected component. |
| 2000 | Number and size of strongly and weakly connected components (SCC, LSCC, WCC, LWCC), diameter of the largest weakly connected component (DWCC), average clustering coefficient (CC), main K-core number (KC), network density (d), and structural virality (SV). | Number of SCCs; size of the largest SCC; number of WCCs; size of the largest WCC; diameter of the largest WCC; average clustering coefficient; main K-core number; density; and structural virality of the largest WCC. |
| 4000 | SCC (network size), LSCC (breaks in mono-directionality), WCC (number of distinct cascades), LWCC (size of the largest cascade), DWCC (depth of the largest cascade), average clustering coefficient (neighbor connectedness), main K-core number (influential users and spreading efficiency), density (proportion of activated potential connections), and structural virality (single large broadcast versus multi-generation viral spread). | Number of strongly connected components; size of the largest strongly connected component; number of weakly connected components; size of the largest weakly connected component; diameter of the largest weakly connected component; average clustering coefficient; main K-core number; density; and structural virality of the largest weakly connected component. |

## Q189

**How do they identify discussions of LGBTQ people in the New York Times?**

[A Framework for the Computational Linguistic Analysis of Dehumanization](https://arxiv.org/pdf/2003.03014) · [arXiv](https://arxiv.org/abs/2003.03014)

- **Human reference 1** — act paragraphs containing any word from a predetermined list of LGTBQ terms

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | They identify LGBTQ discussions by filtering New York Times paragraphs for LGBTQ-related group labels, forming an LGBTQ corpus of 93,977 paragraphs and 7.36 million tokens. | They identify discussions of LGBTQ people by comparing articles’ use of LGBTQ labels, specifically “gay” and “homosexual.” |
| 2000 | They identify relevant New York Times paragraphs using LGBTQ group labels, primarily focusing on gay and homosexual, and include all text in each relevant paragraph, including journalists’ words, direct quotes, paraphrases, and opinion articles. | They identify discussions by extracting New York Times paragraphs containing any term from a predetermined list of LGBTQ labels, matched case- and punctuation-insensitively, then filtering out typically non-news sections such as Arts, Theater, and Movies. |
| 4000 | Unanswerable | They extract paragraphs containing any word from a predetermined list of LGBTQ terms, matching each label case- and punctuation-insensitively, and filter out non-news sections such as Arts, Theater, and Movies. |

## Q190

**What are the other algorithms tested?**

[Sensitive Data Detection and Classification in Spanish Clinical Text: Experiments with BERT](https://arxiv.org/pdf/2003.03106) · [arXiv](https://arxiv.org/abs/2003.03106)

- **Human reference 1** — NER model, CRF classifier trained with sklearn-crfsuite, classifier has been developed that consists of regular-expressions and dictionary look-up
- **Human reference 2** — As the simplest baseline, a sensitive data recogniser and classifier, Conditional Random Fields (CRF), spaCy

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | CRF and spaCy classifiers; the NLNDE domain-dependent (S3) and domain-independent (S2) models; and a BERT+CRF architecture. | Conditional Random Fields, spaCy’s NER system, and Flair. |
| 2000 | Rule-based baseline, CRF classifier, and spaCy entity tagger. | Other machine-learning-based systems, including systems using language-specific features. |
| 4000 | Rule-based baseline, Conditional Random Field (CRF) classifier, spaCy entity tagger/recogniser, and NLNDE models (domain-independent S2 and domain-specific-embedding S3). A BERT+CRF system from mao2019hadoken was also compared on MEDDOCAN. | Simple regular expressions and gazetteers, a CRF-based approach, and spaCy. |

## Q191

**What modern MRC gold standards are analyzed?**

[A Framework for Evaluation of Machine Reading Comprehension Gold Standards](https://arxiv.org/pdf/2003.04642) · [arXiv](https://arxiv.org/abs/2003.04642)

- **Human reference 1** — fit our problem definition and were published in the years 2016 to 2019, have at least \$(2019 - publication\\ year) \\times 20\$ citations
- **Human reference 2** — MSMARCO, HOTPOTQA, RECORD, MULTIRC, NEWSQA, and DROP.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | Unanswerable |
| 2000 | SQuAD, HotpotQA, and four other contemporary MRC datasets (not specified in the evidence). | Unanswerable |
| 4000 | SQuAD, HotpotQA, MultiRC, MsMarco, DROP and ReCoRd. | Unanswerable |

## Q192

**How were the datasets annotated?**

[Multi-SimLex: A Large-Scale Evaluation of Multilingual and Cross-Lingual Lexical Semantic Similarity](https://arxiv.org/pdf/2003.04866) · [arXiv](https://arxiv.org/abs/2003.04866)

- **Human reference 1** — 1. Each annotator must assign an integer score between 0 and 6 (inclusive) indicating how semantically similar the two words in a given pair are. A score of 6 indicates very high similarity (i.e., perfect synonymy), while zero indicates no similarity., 2. Each annotator must score the entire set of 1,888 pairs in the dataset., able to use external sources (e.g. dictionaries, thesauri, WordNet) if required, not able to communicate with each other during the annotation process

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Native speakers of each target language anonymously rated 1,888 translated word pairs, assigning integer similarity scores from 0 to 6 and recording part of speech. Annotators could not communicate or see the original English pairs or others’ scores. Quality control used three rounds: initial rating; reconsideration of each annotator’s highly disagreeing ratings; and removal of annotators with low average Spearman agreement with the others. | The cross-lingual datasets were constructed automatically by intersecting aligned translated concept pairs, creating cross-lingual pairings, and averaging the corresponding monolingual similarity scores. Pairs were retained only if the two monolingual scores differed by no more than 1.2. Quality was verified by bilingual native speakers who provided similarity judgments for sampled pairs. |
| 2000 | Native-speaker annotators independently rated translated word pairs for semantic similarity on an integer scale from 0 to 6, without access to the original English pairs or other annotators’ scores. They also recorded part of speech. Annotation used three rounds: initial ratings of all 1,888 pairs; reconsideration of pairs with strong disagreement (scores at least 1.5 above or below the mean of other annotators); and assessment of annotator agreement using average Spearman correlation, with low-agreement annotators discarded. | They were manually and consistently annotated for semantic similarity across 12 languages, with 1,888 semantically aligned concept pairs per language. Cross-lingual datasets were then constructed automatically by intersecting translated aligned pairs, averaging the corresponding monolingual scores, and retaining pairs whose monolingual scores differed by no more than 1.2. |
| 4000 | Native-speaker annotators independently rated all 1,888 translated word pairs for semantic similarity on an integer 0–6 scale, without access to the original English pairs or other annotators’ scores. Annotation used three rounds: initial scoring; reconsideration of highly disagreeing scores (defined as at least 1.5 points above or below the mean of other annotators); and discarding annotators with low average Spearman agreement with others. | They were manually annotated by native speakers for semantic similarity, using consistent, language-agnostic translation and annotation guidelines. The English word pairs were scored from scratch as part of the Multi-SimLex annotation process; aligned monolingual datasets were created for 12 languages. Cross-lingual pairs were constructed automatically from translated aligned pairs, scored by averaging the corresponding monolingual scores, and retained only when the two monolingual scores differed by at most 1.2. |

## Q193

**What annotations are present in dataset?**

[X-Stance: A Multilingual Multi-Target Dataset for Stance Detection](https://arxiv.org/pdf/2003.08385) · [arXiv](https://arxiv.org/abs/2003.08385)

- **Human reference 1** — answer each question with either \`yes', \`rather yes', \`rather no', or \`no'., can supplement each answer with a comment of at most 500 characters

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Stance labels (favor or against) for question–answer pairs, automatically identified comment language (German, French, Italian or English), and English translations of questions. | Each instance includes a natural-language political question, a natural-language commentary, and a binary stance label: favor or against. Comments are automatically annotated for language (English, French, German, or Italian). Respondent IDs are hashed. |
| 2000 | Stance labels (favor or against) for candidate comments relative to political questions, language annotations (German, French, Italian), question/topic categories consolidated into 12 broad topics, and English translations of questions. | Natural-language political questions (targets), candidate comments, binary stance labels (\`favor\` or \`against\`), and automatically identified language labels (German, French, Italian; English was filtered out). Respondent IDs are hashed. |
| 4000 | Question–comment pairs labeled \`favor\` or \`against\`; language annotations for comments; broad topic categories; and split annotations for training, validation, and four test sets. | Stance labels (\`favor\` or \`against\`), political-question targets, comment language annotations (English, French, German, Italian), and hashed respondent IDs. |

## Q194

**How is "propaganda" defined for the purposes of this study?**

[Cost-Sensitive BERT for Generalisable Sentence Classification with Imbalanced Data](https://arxiv.org/pdf/2003.11563) · [arXiv](https://arxiv.org/abs/2003.11563)

- **Human reference 1** — an intentional and potentially multicast communication, “the expression of an opinion or an action by individuals or groups deliberately designed to influence the opinions or the actions of other individuals or groups with reference to predetermined ends"
- **Human reference 2** — First, propaganda is a social phenomenon and takes place as an act of communication BIBREF19, and so it is more than a simple information-theoretic message of zeros and ones—it also incorporates an addresser and addressee(s), each in phatic contact (typically via broadcast media), ideally with a shared denotational code and contextual surround(s) BIBREF20.

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Unanswerable | “Propaganda” is pragmatically defined as the expression of an opinion or action by individuals or groups deliberately designed to influence the opinions or actions of other individuals or groups with reference to predetermined ends. |
| 2000 | Propaganda is defined as “the expression of an opinion or an action by individuals or groups deliberately designed to influence the opinions or the actions of other individuals or groups with reference to predetermined ends.” | “Propaganda” is pragmatically defined as the deliberate expression of an opinion or action by individuals or groups designed to influence the opinions or actions of others toward predetermined ends. |
| 4000 | Propaganda is defined as “the expression of an opinion or an action by individuals or groups deliberately designed to influence the opinions or actions of other individuals or groups with reference to predetermined ends.” | Propaganda is treated as a sentence-level binary label: a sentence is “propaganda” if it contains manually identified propagandistic fragments; otherwise it is “non-propaganda.” |

## Q195

**Which of the three pretraining tasks is the most helpful?**

[STEP: Sequence-to-Sequence Transformer Pre-training for Document Summarization](https://arxiv.org/pdf/2004.01853) · [arXiv](https://arxiv.org/abs/2004.01853)

- **Human reference 1** — SR
- **Human reference 2** — SR

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Masked Document Generation (MDG) is the best-performing pre-training task. | Unanswerable |
| 2000 | Sentence Reordering (SR) is the most effective pre-training task. | Unanswerable |
| 4000 | Sentence Reordering (SR) is the most effective pre-training task, consistently achieving the highest ROUGE-2 on both CNN/DailyMail and New York Times when trained with additional GIGA-CM data. | Sentence Reordering (SR) is the most effective pre-training task. |

## Q196

**In what way is the offensive dataset not biased by topic, dialect or target?**

[Arabic Offensive Language on Twitter: Analysis and Experiments](https://arxiv.org/pdf/2004.02192) · [arXiv](https://arxiv.org/abs/2004.02192)

- **Human reference 1** — It does not use a seed list to gather tweets so the dataset does not skew to specific topics, dialect, targets.
- **Human reference 2** — our methodology does not use a seed list of offensive words

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | It was built using targeted annotation without a seed list of offensive words, avoiding bias toward particular topics, targets, or dialects. | It uses the dialect-independent vocative pattern “يا ... يا” to select tweets rather than a seed list of offensive words, so it does not favor particular topics, targets, dialects, or offensive expressions. |
| 2000 | It was built without a seed list of offensive words, using the dialect- and topic-independent vocative pattern “يا ... يا” to target tweets for annotation. | It uses the dialect- and topic-independent vocative pattern “يا ... يا” to select tweets rather than a seed list of offensive words, which could skew data toward particular expressions, dialects, topics, or targets. |
| 4000 | It was collected using the topic- and dialect-independent vocative pattern “يا ... يا” rather than a seed list of offensive words, which could skew data toward particular offensive expressions, topics, targets, or dialects. | It avoids seed lists of offensive words and instead samples tweets matching the dialect- and topic-independent vocative pattern “يا ... يا” (“O … O”), which appears across Arabic dialects and does not favor specific offensive expressions or targets. |

## Q197

**How many tweets are in the dataset?**

[Arabic Offensive Language on Twitter: Analysis and Experiments](https://arxiv.org/pdf/2004.02192) · [arXiv](https://arxiv.org/abs/2004.02192)

- **Human reference 1** — 10,000 Arabic tweet dataset
- **Human reference 2** — 10,000

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | 10,000 Arabic tweets | 10,000 tweets. |
| 2000 | 10,000 tweets | 10,000 tweets: 1,915 offensive and 8,085 clean. |
| 4000 | 10,000 tweets | 10,000 tweets. |

## Q198

**What in-domain text did they use?**

[Inexpensive Domain Adaptation of Pretrained Language Models: A Case Study on Biomedical Named Entity Recognition](https://arxiv.org/pdf/2004.03354) · [arXiv](https://arxiv.org/abs/2004.03354)

- **Human reference 1** — PubMed+PMC
- **Human reference 2** — PubMed+PMC (the data used for BioBERTv1.0) and/or CORD-19 (Covid-19 Open Research Dataset)

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Biomedical scientific publications from PubMed and/or PubMed Central (PMC) corpora. | PubMed and PubMed Central (PMC) text: all abstracts and text bodies, tokenized with the BERT basic tokenizer. |
| 2000 | PubMed+PMC and CORD-19 (the Covid-19 Open Research Dataset). | PubMed and PubMed Central (PMC) text for biomedical NER; CORD-19 and/or PubMed+PMC for Covid-19 QA. |
| 4000 | PubMed and PubMed Central (PMC) biomedical scientific publications; for Covid-19 QA, CORD-19, optionally combined with PubMed+PMC. | PubMed+PMC for biomedical NER; CORD-19 and/or PubMed+PMC for Covid-19 QA. |

## Q199

**Do they recommend translating the premise and hypothesis together?**

[Translation Artifacts in Cross-lingual Transfer Learning](https://arxiv.org/pdf/2004.04721) · [arXiv](https://arxiv.org/abs/2004.04721)

- **Human reference 1** — No
- **Human reference 2** — No

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Yes | Unanswerable |
| 2000 | Yes | Unanswerable |
| 4000 | Yes | Yes |

## Q200

**What are examples of these artificats?**

[Translation Artifacts in Cross-lingual Transfer Learning](https://arxiv.org/pdf/2004.04721) · [arXiv](https://arxiv.org/abs/2004.04721)

- **Human reference 1** — the degree of lexical overlap between them, presence of negation words
- **Human reference 2** — hypothesis-only baseline performs better than chance due to cues on their lexical choice and sentence length, NLI models tend to predict entailment for sentence pairs with a high lexical overlap

| Budget | Dense RAG | Structured Markdown |
|---|---|---|
| 1000 | Examples include lexical-choice and sentence-length cues that enable hypothesis-only prediction, high lexical overlap bias toward entailment, and translation inconsistencies caused by lack of context. Translated text may also exhibit simplification, explicitation, normalization, and interference. | Examples include reduced lexical overlap between independently translated premises and hypotheses, and superficial premise–hypothesis patterns being weakened when premises and hypotheses are in different languages. |
| 2000 | Examples include lexical-choice and sentence-length cues that enable hypothesis-only NLI baselines, and high lexical overlap between premise and hypothesis that biases models toward entailment. Independently translating premises and hypotheses can reduce this overlap, creating translation inconsistencies due to lack of context. | Reduced lexical overlap between premises and hypotheses when they are translated independently; altered superficial patterns such as lexical overlap, which NLI models are highly sensitive to. |
| 4000 | Examples include lexical-choice and sentence-length cues that enable hypothesis-only NLI baselines, models predicting entailment for premise–hypothesis pairs with high lexical overlap, and reduced lexical overlap when premises and hypotheses are translated independently. | Independently translating NLI premises and hypotheses can reduce lexical overlap between them and alter shallow patterns such as the presence of negation words. |

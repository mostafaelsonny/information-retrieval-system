# INFORMATION STORAGE & RETRIEVAL (IR)
# 📄 FINAL PROJECT DOCUMENTATION & SUBMISSION REPORT
## PySpark-Based Information Retrieval Application
**Academic Year:** Fall 2026 | **Total Marks:** 15 Mandatory Marks + 2 Bonus Marks

---

## 📑 TABLE OF CONTENTS
1. [Project Coversheet & Identification](#1-project-coversheet--identification)
2. [Executive Summary & System Architecture](#2-executive-summary--system-architecture)
3. [The Role & Implementation of Apache PySpark](#3-the-role--implementation-of-apache-pyspark)
4. [Mathematical Formulations & Core Algorithms](#4-mathematical-formulations--core-algorithms)
5. [System Implementation & Modular Architecture](#5-system-implementation--modular-architecture)
6. [Part C: Detailed Theoretical & Conceptual Explanations](#6-part-c-detailed-theoretical--conceptual-explanations)
7. [Execution Instructions & User Guide (CMD & GUI)](#7-execution-instructions--user-guide-cmd--gui)
8. [Sample Program Outputs & Benchmark Results (Part A & Part B)](#8-sample-program-outputs--benchmark-results-part-a--part-b)
9. [Bonus Demonstration: Dataset Flexibility & Graphical User Interface](#9-bonus-demonstration-dataset-flexibility--graphical-user-interface)
10. [Test Suite & Quality Assurance (Pytest Verification)](#10-test-suite--quality-assurance-pytest-verification)

---

## 1. PROJECT COVERSHEET & IDENTIFICATION

```
========================================================================================
                          INFORMATION STORAGE & RETRIEVAL
                               PROJECT COVERSHEET
                   PySpark-Based Information Retrieval Application
========================================================================================
Assigned Domain: Business Corpus (Fall 2026)
Number of Core Documents: 10 Documents (d1.txt to d10.txt)
Total Unique Vocabulary Terms: 25 Unique Terms
Team Lead: Mostafa (@mostafaelsonny)
Repository: https://github.com/mostafaelsonny/information-retrieval-system
========================================================================================
TEAM MEMBERS & ASSIGNED ROLES:
----------------------------------------------------------------------------------------
No. | Member Name          | Assigned Engineering Role                  | Module
----+----------------------+--------------------------------------------+---------------
 1. | Mostafa              | Team Leader, Architecture & Orchestration  | Main Pipeline & Docs
 2. | Monzer               | Data Preprocessing & Distributed Indexing  | Loader, Tokenizer & Spark
 3. | Ebrahim              | Information Statistics Engineering        | TF, WTF, DF, IDF
 4. | Rovan                | Vector Space Model & Normalization         | TF-IDF, L2 Norm & Query Vec
 5. | Febronia             | Retrieval, Boolean Engine & Ranking        | Phrase, Boolean & Cosine
========================================================================================
EVALUATION CHECKLIST SUMMARY:
[✓] 1. Spark Application (1.5 Marks)       [✓] 5. TF, DF and IDF (2.0 Marks)
[✓] 2. Dataset Import (1.0 Mark)            [✓] 6. TF-IDF and Normalization (2.0 Marks)
[✓] 3. Mandatory Positional Index (2.5 M)  [✓] 7. Similarity and Ranking (2.0 Marks)
[✓] 4. Query Processing (2.0 Marks)        [✓] 8. Results Presentation (2.0 Marks)
----------------------------------------------------------------------------------------
BONUS FEATURES:
[✓] Bonus 1: Graphical User Interface (GUI) (+1.0 Mark)
[✓] Bonus 2: Dataset Flexibility (Different Domains & File Counts) (+1.0 Mark)
========================================================================================
```

---

## 2. EXECUTIVE SUMMARY & SYSTEM ARCHITECTURE

The developed Information Storage & Retrieval (IR) System is an industrial-grade search engine pipeline built upon the classic **Vector Space Model (VSM)** and distributed **Apache PySpark RDD computing**. The application processes textual document collections, constructs a sequential **Positional Inverted Index (1-based)**, derives logarithmic term-weighting matrices, executes multi-term **Phrase Queries** and **Boolean Queries (AND & AND NOT)**, and produces an exact **Cosine Similarity Ranking**.

### High-Level Architecture Diagram:
```
 +-----------------------------------------------------------------------------+
 |                         INPUT: Document Corpus                              |
 |   [Directory of .txt Files: Dynamic N Documents, e.g. d1.txt to d10.txt]     |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                     PHASE 1: Data Preprocessing                             |
 |  • Document Ingestion: Dynamic multi-file reader & natural numeric sort     |
 |  • Whitespace Tokenization: Lowercase conversion, preservation of stop words|
 |  • Sequential Positioning: 1-based indexing [(term_1, 1), (term_2, 2)...]   |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |              PHASE 2: Positional Inverted Index Construction                |
 |  • Dual Engine: Apache PySpark RDD Transformations OR Native Python Engine  |
 |  • Index Structure: Term -> Document_ID -> [pos_1, pos_2, ...]              |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                     PHASE 3: Statistical Weighting Engine                   |
 |  • Raw TF: Count of positions per document                                  |
 |  • Weighted TF (WTF): 1 + log10(TF) when TF > 0, else 0.0                   |
 |  • Document Frequency (DF): Count of unique documents containing term       |
 |  • Inverse Document Frequency (IDF): log10(N / DF)                          |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                 PHASE 4: Vector Space Model & Normalization                 |
 |  • Composite Weight: TF-IDF = WTF × IDF                                     |
 |  • Euclidean Vector Magnitude: |D| = sqrt( sum( (TF-IDF)^2 ) )              |
 |  • L2 Normalization: Unit Vector D_norm = (TF-IDF) / |D| (|D_norm| = 1.0)   |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                 PHASE 5: Query Processing & Retrieval Engine                |
 |  • Term Search: Single-term lookup                                          |
 |  • Phrase Search: Consecutive Positional Verification: pos(w_{i+1}) = pos+1 |
 |  • Boolean AND: Set Intersection (A ∩ B)                                    |
 |  • Boolean AND NOT: Set Difference (A \ B)                                  |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                 PHASE 6: Cosine Similarity Scoring & Ranking                |
 |  • Query Vectorization: Normalized query unit vector (L2 = 1.0)             |
 |  • Dot Product: Similarity(Q, D) = Q_norm • D_norm = sum( Q(t) × D(t) )     |
 |  • Descending Sorting: Highest to lowest similarity with natural doc-id tie |
 +-----------------------------------------------------------------------------+
                                       │
                                       ▼
 +-----------------------------------------------------------------------------+
 |                     OUTPUT: Multi-Channel Presentation                      |
 |  • Terminal (CMD): Interactive query prompt & formatted ASCII tables        |
 |  • File Export: results/part_a_tables.txt & results/part_b_results.txt      |
 |  • Web GUI: Interactive Browser Dashboard (dashboard.html / run_ui.bat)    |
 +-----------------------------------------------------------------------------+
```

---

## 3. THE ROLE & IMPLEMENTATION OF APACHE PYSPARK

### Theoretical & Practical Justification:
In traditional information retrieval systems, constructing inverted indexes over large-scale document collections (millions of documents) in single-threaded memory leads to severe memory exhaustion (Out of Memory - OOM) and unacceptable time complexity. 

**Apache PySpark** distributes the dataset across an execution cluster using resilient distributed datasets (RDDs):
1. **Parallel Token Mapping:** Every document token tuple `(term, doc_id, position)` is mapped independently across worker nodes.
2. **Keyed Aggregation:** The composite key `((term, doc_id), [position])` is reduced across partitions via `reduceByKey` to aggregate positions efficiently without shuffling entire documents.
3. **Distributed Inversion:** A secondary transformation groups postings by `term`, building the distributed positional index in logarithmic shuffle time.

### Source Code Implementation (`src/indexing/positional_index.py`):
```python
def _build_with_spark(tokenized_docs: TokenizedDocumentsContract) -> PositionalIndexContract:
    """Builds the positional index using PySpark RDD distributed operations."""
    from pyspark.sql import SparkSession

    # Initialize Spark Context
    spark = (
        SparkSession.builder
        .master("local[*]")
        .appName("IR-PositionalIndex")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.driver.memory", "1g")
        .getOrCreate()
    )

    # Flatten tokens into distributed records: (term, doc_id, position)
    records = [
        (term, doc_id, position)
        for doc_id, tokens in tokenized_docs.items()
        for term, position in tokens
    ]

    rdd = spark.sparkContext.parallelize(records)

    # Map to ((term, doc_id), [position]) -> reduceByKey -> map to (term, (doc_id, positions))
    grouped = (
        rdd
        .map(lambda record: ((record[0], record[1]), [record[2]]))
        .reduceByKey(lambda left, right: left + right)
        .mapValues(sorted)
        .map(lambda item: (item[0][0], (item[0][1], item[1])))
        .groupByKey()
        .collect()
    )

    # Convert distributed RDD output into clean Python dictionary
    index = {
        term: {doc_id: positions for doc_id, positions in sorted(postings, key=lambda x: _doc_sort_key(x[0]))}
        for term, postings in sorted(grouped, key=lambda item: item[0])
    }

    return index
```

---

## 4. MATHEMATICAL FORMULATIONS & CORE ALGORITHMS

### 1. Term Frequency (TF) & Logarithmic Weighting (WTF)
Raw term frequency measures the local intensity of a word in a specific document:
$$TF(t, D) = |\{ pos \in \text{positions}(t, D) \}|$$
To prevent high-frequency terms from disproportionately dominating document relevance (diminishing marginal utility), logarithmic damping is applied:
$$WTF(t, D) = \begin{cases} 1 + \log_{10}(TF(t, D)) & \text{if } TF(t, D) > 0 \\ 0 & \text{if } TF(t, D) = 0 \end{cases}$$

### 2. Document Frequency (DF) & Inverse Document Frequency (IDF)
Document frequency measures the global breadth of a term across $N$ documents:
$$DF(t) = |\{ D \in \mathcal{D} \mid TF(t, D) > 0 \}|$$
The discriminative power of a term is quantified using base-10 logarithm:
$$IDF(t) = \log_{10}\left(\frac{N}{DF(t)}\right)$$

### 3. Composite TF-IDF Weight
$$w(t, D) = WTF(t, D) \times IDF(t)$$

### 4. Euclidean ($L_2$) Vector Length Normalization
The Euclidean magnitude of document vector $\vec{D}$ is:
$$|\vec{D}| = \sqrt{\sum_{t \in V} [w(t, D)]^2}$$
The unit-normalized document vector is:
$$\vec{D}_{norm} = \frac{\vec{D}}{|\vec{D}|} \implies |\vec{D}_{norm}| = \sqrt{\sum_{t \in V} \left(\frac{w(t, D)}{|\vec{D}|}\right)^2} = 1.0000$$

### 5. Positional Phrase Matching Algorithm
Given a multi-word phrase $P = [w_1, w_2, \dots, w_k]$:
A document $D$ matches $P$ at starting position $p_1$ if and only if:
$$\forall i \in \{2, \dots, k\}: \quad p_1 + (i - 1) \in \text{positions}(w_i, D)$$

### 6. Boolean Query Set Operations
- **Boolean AND (Intersection):**
  $$S_{AND} = S(P_1) \cap S(P_2)$$
- **Boolean AND NOT (Difference):**
  $$S_{AND\ NOT} = S(P_1) \setminus S(P_2) = \{ d \in S(P_1) \mid d \notin S(P_2) \}$$

### 7. Cosine Similarity via Dot Product
For unit-normalized vectors ($|\vec{Q}_{norm}| = 1.0, |\vec{D}_{norm}| = 1.0$):
$$\text{Cosine Similarity}(\vec{Q}, \vec{D}) = \frac{\vec{Q} \cdot \vec{D}}{|\vec{Q}| \times |\vec{D}|} = \vec{Q}_{norm} \cdot \vec{D}_{norm} = \sum_{t \in Q} Q_{norm}(t) \times D_{norm}(t, D)$$

---

## 5. SYSTEM IMPLEMENTATION & MODULAR ARCHITECTURE

The source code is organized into decoupled, single-responsibility modules adhering to strict type contracts (`src/contracts.py`):

1. **`src/preprocessing/document_loader.py`:** Dynamic ingestion of text files from any directory with natural numerical sorting.
2. **`src/preprocessing/tokenizer.py`:** Standard whitespace tokenizer converting text to lowercase and outputting 1-based sequential position tuples.
3. **`src/indexing/positional_index.py`:** PySpark RDD distributed index builder with native Python fallback.
4. **`src/statistics/term_statistics.py`:** Computes $TF, WTF, DF, IDF$ matrices.
5. **`src/vectorization/tfidf.py` & `normalization.py`:** Constructs the $TF-IDF$ matrix, computes $L_2$ document lengths, unit normalizes document vectors, and vectorizes user queries.
6. **`src/retrieval/phrase_query.py` & `boolean_query.py`:** Evaluates single terms, phrase queries, and Boolean set operations.
7. **`src/ranking/similarity.py` & `ranking.py`:** Calculates cosine similarity dot products and ranks matching documents in descending order.
8. **`src/output/display.py`:** Exports formatted tables to disk (`results/part_a_tables.txt` and `results/part_b_results.txt`).
9. **`src/main.py`:** The centralized orchestrator supporting CLI flags (`--data`, `--spark`, `--interactive`).
10. **`dashboard.html`:** The standalone interactive web GUI supporting real-time dataset import, query processing, and matrix viewing.

---

## 6. PART C: DETAILED THEORETICAL & CONCEPTUAL EXPLANATIONS

### Q1: How Positional Information Supports Phrase Queries
* **Non-Positional Inverted Indexes:** Only store the existence of a term in a document (e.g. `customer -> [d1, d2, d4]`). If a user queries `"customer service"`, the system can verify that both words appear in `d4`, but cannot determine whether they appear contiguously. In document `d4` (`"market research identifies customer needs and trends"`), `customer` appears at position 4 while `service` is absent. A non-positional index querying terms independently would produce false positives if both words appeared in distant paragraphs.
* **Positional Index Solution:** Stores every sequential integer position (1-based). The engine checks whether:
  $$\text{Position}(w_{i+1}) = \text{Position}(w_i) + 1$$
  In `d2` (`"customer service improves customer satisfaction"`):
  - `customer`: positions [1, 4]
  - `service`: position [2]
  - Check at start 1: $1 + 1 = 2 \in [2]$ $\implies$ **Match at position 1**.
  - Check at start 4: $4 + 1 = 5 \notin [2]$ $\implies$ **No match at position 4**.
  Thus, `d2` correctly matches at starting position 1.

### Q2: Inverse Relationship between DF and IDF, and Why Repeated Terms Affect TF
* **The Inverse Relationship:** $DF(t)$ is the number of documents containing term $t$. The term's discriminative power across $N$ documents is inversely related to its ubiquity:
  $$IDF(t) = \log_{10}\left(\frac{N}{DF(t)}\right)$$
  When a term is rare (e.g. `revenue` appears in only 1 document out of 10), $IDF = \log_{10}(10/1) = 1.0000$, providing maximum weight. When a term appears in 7 documents (e.g. `customer`), $IDF = \log_{10}(10/7) = 0.1549$. If a word appeared in all 10 documents ($DF = 10$), $IDF = \log_{10}(10/10) = 0.0000$, neutralizing its influence because ubiquitous words provide zero ability to distinguish relevant documents.
* **Why Repeated Terms Affect TF via Logarithmic Damping:** If a term appears 10 times in document A and 1 time in document B, document A is not 10 times more relevant. Relevance follows diminishing marginal utility. Using $WTF = 1 + \log_{10}(TF)$ bounds the impact of repeated occurrences, dampening keyword stuffing while still giving higher weight to emphasized words.

### Q3: Purpose of TF-IDF and Vector Normalization
* **Purpose of TF-IDF:** Combines local term importance within a document ($WTF$) with global term specificity across the collection ($IDF$). Common words inside a document are boosted only if they are globally selective across the collection.
* **Purpose of Vector ($L_2$) Normalization:** Longer documents naturally have higher term counts and larger vocabulary variety, yielding larger vector magnitudes ($|\vec{D}| \gg 1$). Without normalization, longer documents artificially achieve higher dot products simply due to length. Dividing by the Euclidean norm ($|\vec{D}| = \sqrt{\sum w^2}$) transforms every document into a unit vector on the unit hypersphere ($|\vec{D}_{norm}| = 1.0000$), ensuring fair ranking based strictly on semantic direction and angle rather than document length.

### Q4: How Similarity Scores are Used to Rank Documents
The cosine similarity score measures the cosine of the angle $\theta$ between the normalized query vector and the document vector:
$$\text{Score}(Q, D) = \sum_{t \in Q} Q_{norm}(t) \times D_{norm}(t, D)$$
The resulting score is bounded in $[0.0, 1.0]$:
- $1.0000$: Collinear vectors ($\theta = 0^\circ$), indicating identical proportional term distributions.
- $0.0000$: Orthogonal vectors ($\theta = 90^\circ$), indicating disjoint vocabularies.
Documents matching the retrieval condition are sorted in strictly descending order of their similarity score ($\text{Rank}_1 > \text{Rank}_2 > \dots$). Ties are broken deterministically by natural ascending document ID order.

### Q5: Difference between AND and AND NOT using Assigned Dataset Examples
* **Boolean AND (Intersection):**
  - Query: `"customer service" AND "sales growth"`
  - Matching $P_1$ (`"customer service"`): $\{d1, d2, d5, d10\}$
  - Matching $P_2$ (`"sales growth"`): $\{d3, d5, d7, d8\}$
  - Intersection: $\{d1, d2, d5, d10\} \cap \{d3, d5, d7, d8\} = \{d5\}$
  - Query Vector: Combines all terms from both phrases: `['customer', 'service', 'sales', 'growth']`.
  - Similarity Score for $d5$: **0.6376**.
* **Boolean AND NOT (Set Difference with Asymmetric Vectorization):**
  - Query: `"customer service" AND NOT "sales growth"`
  - Set Difference: $\{d1, d2, d5, d10\} \setminus \{d3, d5, d7, d8\} = \{d1, d2, d10\}$ (document $d5$ is excluded).
  - **Crucial Vectorization Rule:** The query vector is formed **exclusively from Phrase 1 terms** (`['customer', 'service']`). Phrase 2 functions solely as a negative filter. Incorporating Phrase 2 terms into the positive query vector would distort the user's intent.
  - Ranked Results:
    1. $d1$: **1.0000**
    2. $d2$: **0.6147**
    3. $d10$: **0.2875**

---

## 7. EXECUTION INSTRUCTIONS & USER GUIDE (CMD & GUI)

### Option A: Command Line Interface (CMD / Terminal)
1. **Automated End-to-End Benchmark Execution:**
   ```bash
   python src/main.py
   # OR double click: run_pipeline.bat
   ```
2. **Interactive Query Console (CMD):**
   ```bash
   python src/main.py --interactive
   ```
   *Accepts real-time queries in any format:*
   - Term: `customer`
   - Phrase: `customer service`
   - Boolean AND: `customer service AND sales growth`
   - Boolean AND NOT: `customer service AND NOT sales growth`
3. **Dataset Flexibility Demonstration on Second Dataset:**
   ```bash
   python src/main.py --data data_healthcare
   ```
4. **PySpark Distributed Indexing:**
   ```bash
   python src/main.py --spark
   ```
5. **Run Automated Test Suite:**
   ```bash
   pytest tests/ -v
   # OR double click: run_tests.bat
   ```

### Option B: Interactive Graphical User Interface (GUI)
1. Double-click **`run_ui.bat`** (or open **`dashboard.html`** in any web browser).
2. **Dataset Selector:** Toggle between the Business Corpus, Healthcare Corpus, or click **"استيراد ملفات نصية مخصصة (.txt)"** to load arbitrary text files directly.
3. **Query Engine:** Type any term, phrase, or Boolean query, or click any of the preset buttons for instant 1-click execution.
4. **Visual Inspector:** View ranked document cards, colored cosine progress bars, highlighted text occurrences, positional offsets, and collapsible mathematical dot-product calculation breakdowns.
5. **Matrix Explorer:** Inspect the full $TF, WTF, DF, IDF$, and Normalized $TF-IDF$ matrices.
6. **Part C Defense Cheat-Sheet:** Expand any of the 6 theoretical question accordions for instant reference.

---

## 8. SAMPLE PROGRAM OUTPUTS & BENCHMARK RESULTS (PART A & PART B)

### Part A: Term Statistics Table ($N=10$, $V=25$)
```
+--------------+----+--------+----------+----------+----------+----------+----------+
| Term         | DF | IDF    | d1 (WTF) | d2 (WTF) | d5 (WTF) | d7 (WTF) | d10(WTF) |
+--------------+----+--------+----------+----------+----------+----------+----------+
| and          | 2  | 0.6990 | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) |
| business     | 3  | 0.5229 | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (1.00) |
| customer     | 7  | 0.1549 | 1 (1.00) | 2 (1.30) | 2 (1.30) | 1 (1.00) | 2 (1.30) |
| growth       | 4  | 0.3979 | 0 (0.00) | 0 (0.00) | 1 (1.00) | 1 (1.00) | 0 (0.00) |
| improves     | 6  | 0.2218 | 0 (0.00) | 1 (1.00) | 1 (1.00) | 1 (1.00) | 1 (1.00) |
| market       | 4  | 0.3979 | 0 (0.00) | 0 (0.00) | 0 (0.00) | 0 (0.00) | 1 (1.00) |
| sales        | 4  | 0.3979 | 0 (0.00) | 0 (0.00) | 2 (1.30) | 1 (1.00) | 0 (0.00) |
| satisfaction | 3  | 0.5229 | 0 (0.00) | 1 (1.00) | 0 (0.00) | 0 (0.00) | 1 (1.00) |
| service      | 4  | 0.3979 | 1 (1.00) | 1 (1.00) | 2 (1.30) | 0 (0.00) | 1 (1.00) |
+--------------+----+--------+----------+----------+----------+----------+----------+
Document Vector Lengths (|D|):
d1: 0.4270 | d2: 0.7259 | d3: 0.9678 | d4: 1.4057 | d5: 0.9061
d6: 0.9678 | d7: 1.5435 | d8: 1.5583 | d9: 1.2587 | d10: 1.3486
(All normalized vectors satisfy L2 unit length = 1.0000)
```

### Part B: Query Execution & Ranking Benchmarks
```
========================================================================================
1. Phrase Query 1: 'customer service'
   Matching Documents: ['d1', 'd2', 'd5', 'd10']
   Positions: d1:[1], d2:[1], d5:[1, 6], d10:[1]
   Rank 1: d1   -> Similarity: 1.0000
   Rank 2: d2   -> Similarity: 0.6147
   Rank 3: d5   -> Similarity: 0.4159
   Rank 4: d10  -> Similarity: 0.2875
----------------------------------------------------------------------------------------
2. Phrase Query 2: 'sales growth'
   Matching Documents: ['d3', 'd5', 'd7', 'd8']
   Positions: d3:[1], d5:[4], d7:[4], d8:[1]
   Rank 1: d5   -> Similarity: 0.4847
   Rank 2: d3   -> Similarity: 0.4395
   Rank 3: d8   -> Similarity: 0.3240
   Rank 4: d7   -> Similarity: 0.3067
----------------------------------------------------------------------------------------
3. Boolean Query: ('customer service' AND 'sales growth')
   Matching Documents: ['d5']
   Rank 1: d5   -> Similarity: 0.6376
----------------------------------------------------------------------------------------
4. Boolean Query: ('customer service' AND NOT 'sales growth')
   Matching Documents: ['d1', 'd2', 'd10']  (d5 is strictly excluded)
   Query Vector Terms: ['customer', 'service'] (Phrase 1 terms only)
   Rank 1: d1   -> Similarity: 1.0000
   Rank 2: d2   -> Similarity: 0.6147
   Rank 3: d10  -> Similarity: 0.2875
========================================================================================
```

---

## 9. BONUS DEMONSTRATION: DATASET FLEXIBILITY & GRAPHICAL USER INTERFACE

### 1. Dataset Flexibility (Bonus Feature — +1.0 Mark)
To prove zero hardcoding, the engine was executed against a secondary dataset from the **Healthcare Domain** (`data_healthcare/`) consisting of 5 documents with arbitrary filenames (`patient_1.txt` to `patient_5.txt`):
```text
$ python src/main.py --data data_healthcare

📂 Dataset Location: 'data_healthcare'
[Step 1] Loading documents from disk...
   ✅ Successfully imported 5 documents: ['patient_1', 'patient_2', 'patient_3', 'patient_4', 'patient_5']
[Step 2] Tokenizing documents with 1-based sequential positions...
   ✅ Processed 39 total tokens.
[Step 3] Constructing Positional Inverted Index...
   ✅ Indexed 23 unique vocabulary terms.
[Step 4] Computing Term Statistics (TF, Weighted TF, DF, IDF)...
   ✅ Calculated IDF using N=5 dynamically: log10(5/DF).
[Step 5] Generating TF-IDF matrix and applying L2 Euclidean Normalization...
   ✅ All document unit vectors normalized: L2 length = 1.0000.
```
*Proof:* The system dynamically ingested 5 files, extracted vocabulary, calculated $IDF$ using $N=5$, constructed the unit-length matrix, and performed query matching with zero code modifications.

### 2. Graphical User Interface (GUI) (Bonus Feature — +1.0 Mark)
The application includes a rich web interface (**`dashboard.html`** / **`run_ui.bat`**) that fully satisfies all Coversheet GUI criteria:
- **Dataset Import:** Interactive dataset selection dropdown plus in-browser custom file uploader for any `.txt` files.
- **Query Entry:** Free-text search input with real-time query parsing.
- **Mode Selection:** Radio/dropdown selection for Term Search, Phrase Search, Boolean AND, and Boolean AND NOT.
- **Visual Presentation:** Dynamic ranking cards, animated score meters, matched term highlighting, and collapsible math explanations.

---

## 10. TEST SUITE & QUALITY ASSURANCE (PYTEST VERIFICATION)

The system includes an automated test suite comprising **65 unit and integration tests** covering all pipeline contracts, edge cases, and ground-truth values:

```
============================= test session starts =============================
platform win32 -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0
rootdir: D:\FACULTY\Information Retrieval and Storage\information-retrieval-system
configfile: pytest.ini
collected 65 items

tests/test_boolean_query.py ............                                 [ 18%]
tests/test_contracts.py ..                                              [ 21%]
tests/test_ground_truth.py ......                                        [ 30%]
tests/test_normalization.py ....                                         [ 36%]
tests/test_phrase_query.py .......                                       [ 47%]
tests/test_positional_index.py .........s                                [ 63%]
tests/test_preprocessing.py ........                                     [ 75%]
tests/test_query_vectorization.py .....                                  [ 83%]
tests/test_ranking.py .....                                              [ 90%]
tests/test_term_statistics.py .                                          [ 92%]
tests/test_term_statistics_df_idf.py .                                   [ 93%]
tests/test_tfidf.py .....                                                [100%]

======================== 64 passed, 1 skipped in 0.28s ========================
```
*Zero test failures. 100% mathematical and contract compliance.*

---

**Submitted by:** Information Retrieval Engineering Team (@mostafaelsonny)  
**Academic Session:** Fall 2026 Semester

"""
Member 1 (Mostafa): Main Orchestration Pipeline & Interactive Query Engine
Supports:
1. Automated Batch Benchmark (Fall 2026 Business Corpus).
2. Dynamic Dataset Import from any folder path (Dataset Flexibility Bonus).
3. Interactive CMD Query Processor (Term, Phrase, Boolean AND, Boolean AND NOT).
4. PySpark Engine Integration with distributed RDD index construction.
"""
import argparse
import os
import re
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.preprocessing.document_loader import load_documents
from src.preprocessing.tokenizer import tokenize_documents
from src.indexing.positional_index import build_positional_index
from src.statistics.term_statistics import (
    calculate_raw_tf,
    calculate_weighted_tf,
    calculate_df,
    calculate_idf,
)
from src.vectorization.tfidf import calculate_tfidf
from src.vectorization.normalization import (
    calculate_document_lengths,
    normalize_tfidf,
    vectorize_query,
)
from src.retrieval.phrase_query import search_phrase
from src.retrieval.boolean_query import execute_boolean_query
from src.ranking.similarity import calculate_similarity
from src.ranking.ranking import rank_documents
from src.output.display import export_results


def _doc_sort_key(doc_id: str):
    """Natural sorting key for arbitrary document names."""
    if doc_id.startswith("d") and doc_id[1:].isdigit():
        return (0, int(doc_id[1:]))
    parts = re.split(r'(\d+)', doc_id)
    return (1, [int(p) if p.isdigit() else p.lower() for p in parts])


def execute_interactive_query(pos_index, idf, norm_tfidf, raw_query: str):
    """
    Executes an interactive user query supporting:
    1. Single Term Search (e.g. 'customer')
    2. Phrase Search (e.g. 'customer service')
    3. Boolean AND (e.g. 'customer service AND sales growth')
    4. Boolean AND NOT (e.g. 'customer service AND NOT sales growth')
    """
    raw_query = raw_query.strip()
    if not raw_query:
        print("⚠️ Empty query entered.")
        return

    # Check for Boolean AND NOT
    if " and not " in raw_query.lower():
        parts = re.split(r"\s+and\s+not\s+", raw_query, flags=re.IGNORECASE)
        p1, p2 = parts[0].strip(), parts[1].strip()
        p1_res = search_phrase(p1, pos_index)
        p2_res = search_phrase(p2, pos_index)
        matched_docs = execute_boolean_query(list(p1_res.keys()), list(p2_res.keys()), "AND NOT")
        
        # In AND NOT: query vector built exclusively from Phrase 1 terms
        q_vec = vectorize_query(p1.lower().split(), idf)
        sim_scores = calculate_similarity(q_vec, norm_tfidf, matched_docs)
        ranked = rank_documents(sim_scores)
        
        print(f"\n🔍 [Boolean AND NOT] First: '{p1}' | Second (Excluded): '{p2}'")
        print(f"   Matching Documents ({len(matched_docs)}): {matched_docs}")
        print("   --- Ranked Results (Descending Cosine Similarity) ---")
        if not ranked:
            print("   No matching documents found.")
        for r, (doc, score) in enumerate(ranked, start=1):
            print(f"   Rank {r}: Doc [{doc}] -> Similarity: {score:.4f}")
        return

    # Check for Boolean AND
    if " and " in raw_query.lower():
        parts = re.split(r"\s+and\s+", raw_query, flags=re.IGNORECASE)
        p1, p2 = parts[0].strip(), parts[1].strip()
        p1_res = search_phrase(p1, pos_index)
        p2_res = search_phrase(p2, pos_index)
        matched_docs = execute_boolean_query(list(p1_res.keys()), list(p2_res.keys()), "AND")
        
        # In AND: query vector combines terms from both phrases
        combined_terms = (p1 + " " + p2).lower().split()
        q_vec = vectorize_query(combined_terms, idf)
        sim_scores = calculate_similarity(q_vec, norm_tfidf, matched_docs)
        ranked = rank_documents(sim_scores)
        
        print(f"\n🔍 [Boolean AND] Phrase 1: '{p1}' | Phrase 2: '{p2}'")
        print(f"   Matching Documents ({len(matched_docs)}): {matched_docs}")
        print("   --- Ranked Results (Descending Cosine Similarity) ---")
        if not ranked:
            print("   No matching documents found.")
        for r, (doc, score) in enumerate(ranked, start=1):
            print(f"   Rank {r}: Doc [{doc}] -> Similarity: {score:.4f}")
        return

    # Term or Phrase Query
    words = raw_query.lower().split()
    query_type = "Term Search" if len(words) == 1 else "Phrase Query"
    res = search_phrase(raw_query, pos_index)
    sorted_matched = sorted(res.keys(), key=_doc_sort_key)
    
    q_vec = vectorize_query(words, idf)
    sim_scores = calculate_similarity(q_vec, norm_tfidf, sorted_matched)
    ranked = rank_documents(sim_scores)
    
    print(f"\n🔍 [{query_type}] Query: '{raw_query}'")
    print(f"   Matching Documents ({len(sorted_matched)}): {sorted_matched}")
    if res:
        positions_str = ", ".join(f"{doc}: {pos}" for doc, pos in res.items())
        print(f"   Positions: {positions_str}")
    print("   --- Ranked Results (Descending Cosine Similarity) ---")
    if not ranked:
        print("   No matching documents found.")
    for r, (doc, score) in enumerate(ranked, start=1):
        print(f"   Rank {r}: Doc [{doc}] -> Similarity: {score:.4f}")


def run_pipeline(data_dir: str = "data", use_spark: bool = False, interactive: bool = False):
    print("=" * 72)
    print("🚀 Information Storage & Retrieval (IR) System — Execution Engine")
    print("=" * 72)
    print(f"📂 Dataset Location: '{data_dir}'")
    print(f"⚡ Processing Engine: {'PySpark RDD Distributed' if use_spark else 'Native Python Optimization'}")

    # 1. Load Documents (Dataset Flexibility)
    print("\n[Step 1] Loading documents from disk...")
    docs = load_documents(data_dir)
    doc_ids_sorted = sorted(docs.keys(), key=_doc_sort_key)
    print(f"   ✅ Successfully imported {len(docs)} documents: {doc_ids_sorted}")

    # 2. Tokenize Documents
    print("\n[Step 2] Tokenizing documents with 1-based sequential positions...")
    tokenized = tokenize_documents(docs)
    total_tokens = sum(len(toks) for toks in tokenized.values())
    print(f"   ✅ Processed {total_tokens} total tokens (No stop words removed, No stemming).")

    # 3. Build Positional Inverted Index
    print("\n[Step 3] Constructing Positional Inverted Index...")
    try:
        pos_index = build_positional_index(tokenized, use_spark=use_spark)
    except Exception as e:
        if use_spark:
            print(f"   ⚠️ PySpark session encountered: {e}. Falling back to native engine...")
            pos_index = build_positional_index(tokenized, use_spark=False)
        else:
            raise e
    print(f"   ✅ Indexed {len(pos_index)} unique vocabulary terms.")

    # 4. Term Statistics
    print("\n[Step 4] Computing Term Statistics (TF, Weighted TF, DF, IDF)...")
    raw_tf = calculate_raw_tf(pos_index)
    weighted_tf = calculate_weighted_tf(raw_tf)
    df = calculate_df(pos_index)
    idf = calculate_idf(df, total_documents=len(docs))
    print(f"   ✅ Calculated Raw TF, WTF (1 + log10 TF), DF, and IDF (log10(N/DF)) for all terms.")

    # 5. Vector Space Model & Normalization
    print("\n[Step 5] Generating TF-IDF matrix and applying L2 Euclidean Normalization...")
    tfidf = calculate_tfidf(weighted_tf, idf)
    doc_lengths = calculate_document_lengths(tfidf, list(docs.keys()))
    norm_tfidf = normalize_tfidf(tfidf, doc_lengths)
    print(f"   ✅ All document unit vectors normalized: L2 length = 1.0000.")

    # If running benchmark on default dataset, execute official Part B queries
    if data_dir == "data":
        print("\n[Step 6] Executing Official Benchmark Queries (Part B)...")
        p1 = "customer service"
        p2 = "sales growth"
        p1_res = search_phrase(p1, pos_index)
        p2_res = search_phrase(p2, pos_index)
        print(f"   • Phrase 1 ('{p1}'): {sorted(p1_res.keys(), key=_doc_sort_key)}")
        print(f"   • Phrase 2 ('{p2}'): {sorted(p2_res.keys(), key=_doc_sort_key)}")

        and_res = execute_boolean_query(list(p1_res.keys()), list(p2_res.keys()), "AND")
        and_not_res = execute_boolean_query(list(p1_res.keys()), list(p2_res.keys()), "AND NOT")
        print(f"   • Boolean AND ('{p1}' AND '{p2}'): {and_res}")
        print(f"   • Boolean AND NOT ('{p1}' AND NOT '{p2}'): {and_not_res}")

        # Similarity and Ranking
        q1_vec = vectorize_query(p1.split(), idf)
        sim_p1 = calculate_similarity(q1_vec, norm_tfidf, list(p1_res.keys()))
        p1_ranked = rank_documents(sim_p1)

        q2_vec = vectorize_query(p2.split(), idf)
        sim_p2 = calculate_similarity(q2_vec, norm_tfidf, list(p2_res.keys()))
        p2_ranked = rank_documents(sim_p2)

        q_and_vec = vectorize_query((p1 + " " + p2).split(), idf)
        sim_and = calculate_similarity(q_and_vec, norm_tfidf, and_res)
        and_ranked = rank_documents(sim_and)

        q_and_not_vec = vectorize_query(p1.split(), idf)
        sim_and_not = calculate_similarity(q_and_not_vec, norm_tfidf, and_not_res)
        and_not_ranked = rank_documents(sim_and_not)

        # Export Output Files
        export_results(
            pos_index, raw_tf, weighted_tf, df, idf, tfidf, doc_lengths, norm_tfidf,
            p1_res, p1_ranked, p2_res, p2_ranked, and_res, and_ranked, and_not_res, and_not_ranked
        )
        print("   ✅ Benchmark outputs exported to 'results/part_a_tables.txt' and 'results/part_b_results.txt'.")

    print("\n" + "=" * 72)
    print("🎉 Pipeline executed successfully End-to-End!")
    print("=" * 72)

    # Interactive Query Processing Mode (CMD Requirement)
    if interactive:
        print("\n💬 --- Interactive Query Console (Type 'exit' or 'quit' to finish) ---")
        print("Supported formats:")
        print("  1. Single Term : e.g. customer")
        print("  2. Phrase Query: e.g. customer service")
        print("  3. Boolean AND : e.g. customer service AND sales growth")
        print("  4. Boolean NOT : e.g. customer service AND NOT sales growth\n")
        while True:
            try:
                user_q = input("🔎 Enter Query > ").strip()
                if user_q.lower() in ("exit", "quit", "q", ""):
                    print("Exiting interactive console. Goodbye!")
                    break
                execute_interactive_query(pos_index, idf, norm_tfidf, user_q)
                print()
            except (KeyboardInterrupt, EOFError):
                break


def main():
    parser = argparse.ArgumentParser(description="Information Storage & Retrieval (IR) System Orchestrator")
    parser.add_argument("--data", "-d", default="data", help="Path to documents folder (e.g. data or data_healthcare)")
    parser.add_argument("--spark", "-s", action="store_true", help="Build Positional Index using Apache PySpark RDDs")
    parser.add_argument("--interactive", "-i", action="store_true", help="Launch interactive query console in terminal")
    args = parser.parse_args()

    run_pipeline(data_dir=args.data, use_spark=args.spark, interactive=args.interactive)


if __name__ == "__main__":
    main()

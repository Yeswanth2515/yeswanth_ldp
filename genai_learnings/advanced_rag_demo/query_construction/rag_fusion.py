
DEFAULT_K = 60


def reciprocal_rank_fusion(
    result_lists,
    k=DEFAULT_K
):
    """
    Combine multiple ranked result lists using RRF.

    Each result list contains document identifiers
    ordered from most relevant to least relevant.
    """

    rrf_scores = {}

    for result_list in result_lists:

        for rank, document_id in enumerate(
            result_list,
            start=1
        ):

            score = 1 / (k + rank)

            if document_id not in rrf_scores:
                rrf_scores[document_id] = 0

            rrf_scores[document_id] += score

    ranked_documents = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_documents


def main():

    print("RAG-FUSION: RECIPROCAL RANK FUSION")
    print("=" * 65)

    # Sample rankings from our previous laptop searches.
    query_1_results = [
        "Microsoft Surface 7 (32 GB)",
        "Microsoft Surface 7 (16 GB)",
        "Microsoft Surface 7 (16 GB, 1024 GB)",
        "Lenovo IdeaPad 3",
        "Microsoft Surface 7 (16 GB, 512 GB)"
    ]

    query_2_results = [
        "Dell XPS 9345",
        "Lenovo IdeaPad 3",
        "ASUS Vivobook Go 15",
        "ASUS Vivobook Go 15 (second variant)",
        "Microsoft Surface 7 (32 GB)"
    ]

    query_3_results = [
        "Dell XPS 9345",
        "Microsoft Surface 7 (16 GB, 1024 GB)",
        "Microsoft Surface 7 (32 GB)",
        "HP OmniBook 5 (512 GB)",
        "HP OmniBook 5 (1024 GB)"
    ]

    result_lists = [
        query_1_results,
        query_2_results,
        query_3_results
    ]

    print("\nCombining three retrieval rankings using RRF...")

    fused_results = reciprocal_rank_fusion(
        result_lists,
        k=DEFAULT_K
    )

    print("\nFINAL FUSED RANKING")
    print("=" * 65)

    for rank, (document_id, score) in enumerate(
        fused_results,
        start=1
    ):
        print(f"\nRank: {rank}")
        print(f"Laptop: {document_id}")
        print(f"RRF Score: {score:.6f}")
        print("-" * 65)


if __name__ == "__main__":
    main()

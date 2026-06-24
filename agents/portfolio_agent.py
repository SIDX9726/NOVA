def portfolio_agent(tenders):
    return sorted(
        tenders,
        key=lambda x: x["suitability"],
        reverse=True
    )

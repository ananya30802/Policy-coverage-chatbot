def displayInformation(results):
    print("\nFINAL COVERAGE ADVISORY REPORT\n")
    for r in results:
        print(f"Coverage Type : {r['coverageType']}")
        print(f"Risk Level   : {r['risk']}")
        print(f"Advice       : {r['recommendation']}")
        print("-" * 40)

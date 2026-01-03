import json
from functions.extract import extractData
from functions.filter import filterData
from functions.display import displayInformation
from dl.predict_risk import predictRisk
from llm.llm_reasoning import llmReasoning

# Load user policy data
currentPolicies = json.load(open("data/current_policies.json"))

# Load recommendation rules
solutionsTable = json.load(open("data/solutions_table.json"))

# STEP 1: Extract structured features
extractedData = extractData(currentPolicies)

# STEP 2: Deep Learning risk prediction
riskPredictions = predictRisk(extractedData)

# STEP 3: Filter high-risk coverages
highRisk = filterData(riskPredictions, "High")

# STEP 4: LLM-style reasoning & advice
finalAdvice = llmReasoning(highRisk, solutionsTable)

# STEP 5: Display results
displayInformation(finalAdvice)


# Organize files in the folder by type

# Base folder containing the files
LIST "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1"

# Create categorized destination folders
CREATE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Finance"
CREATE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Rental"
CREATE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Research"
CREATE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Design"

# Move files into the appropriate folders
MOVE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Invoice - 0628.pdf" "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Finance/"
MOVE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/RENTAL AGREEMENT.PDF" "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Rental/"
MOVE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Evaluating_Socratic_Teaching_Capabilities_in_Large_Language_Models__A_Benchmark_for_Mathematics_Education__1_ (1).pdf" "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Research/"
MOVE "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/CM Design 16.png" "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Design/"

# Verify results
LIST "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Finance"
LIST "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Rental"
LIST "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Research"
LIST "/Users/yusun/workspace/cs4990/ai_agent_example_1/test_folder_1/Design"
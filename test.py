import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
data = pd.read_excel('nigerian_presidents_list.xlsx')

# Show column names to find correct one
print(data.columns)

# Plot histogram (use a real column name from output above)
data['Years_in_Office'].hist()
plt.title('Years in Office Distribution')
plt.xlabel('Years')
plt.ylabel('Number of Presidents')
plt.show()

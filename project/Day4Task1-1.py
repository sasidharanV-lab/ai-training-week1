# %%
numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total = total + number
    print(number)

print("Total:", total)

# %% [markdown]
# # Python Data Engineering
# 
# ## Jupyter Notebook Practice
# 
# ### List Comprehension vs For Loop

# %% [markdown]
# List comprehension:

# %%
numbers = list(range(1000))

%timeit [number * 2 for number in numbers]

# %% [markdown]
# For loop:

# %%
numbers = list(range(1000))

def using_for_loop():
    result = []

    for number in numbers:
        result.append(number * 2)

    return result
 
 %timeit using_for_loop()



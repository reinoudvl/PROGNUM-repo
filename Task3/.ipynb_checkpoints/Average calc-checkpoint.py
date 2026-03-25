#!/usr/bin/env python
# coding: utf-8

# In[32]:


masses = [1.9891e+30, 1.8986e+27, 
          5.6846e+26, 1.0243e+26, 8.6810e+25,
          5.9736e+24, 4.8685e+24, 6.4185e+23, 
          3.3022e+23, 7.349e+22, 1.25e22]

moon = 7.349e+22


for M in masses:
    if M > moon:
        print(M)

print()
        
sm = masses[-5::1]
print(sm)

su = sum(sm)/len(sm)
print(su)




# In[ ]:





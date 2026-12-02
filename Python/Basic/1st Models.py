#Conditional Statement Model
import torch
import torch.nn as nn

# 1. New Input: Let's assume these 4 features represent
image_features = torch.tensor([[0.15, 0.85, 0.25, 0.70]])

# 2. Updated Network Architecture
model = nn.Sequential(
    nn.Linear(4, 12),
    nn.ReLU(),
    nn.Linear(12, 1),
    nn.Sigmoid()
)

# 3. Get prediction
# Note: We use torch.no_grad() because we aren't training right now
with torch.no_grad():
    prediction = model(image_features)


prob = prediction.item()
print(f"Probability of being a Dog: {prob:.4f}")

# 4. Interpret the result

if prob==0.5:
  print("Couldn't classify the image")
elif prob>0.5:
  print("Cat")
else:
  print("Dog")


# loop list model 
from sklearn.datasets import load_breast_cancer       # স্তন ক্যান্সার ডেটাসেট ইমপোর্ট করা হচ্ছে
from sklearn.model_selection import train_test_split  # ডেটা ভাগ করার ফাংশন ইমপোর্ট করা হচ্ছে
from sklearn.neighbors import KNeighborsClassifier    # KNN অ্যালগরিদম ইমপোর্ট করা হচ্ছে

data = load_breast_cancer()# ডেটাসেট লোড করে data ভেরিয়েবলে রাখা হচ্ছে
X, y = data.data, data.target# X-এ ফিচার (features) এবং y-তে ফলাফল (target) রাখা হচ্ছে
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)# ডেটাকে ট্রেইনিং (৭০%) এবং টেস্টিং (৩০%) অংশে ভাগ করা হচ্ছে

k_values = range(1, 51)# ১ থেকে ৫০ পর্যন্ত K এর মান তৈরি করা হচ্ছে
accuracies = []# অ্যাকুরেসি স্কোরগুলো সেভ করার জন্য ফাঁকা লিস্ট
print(f"{'K Value'} | {'Test Accuracy'}")# আউটপুটের হেডার প্রিন্ট করা হচ্ছে

# প্রতিটি K এর মানের জন্য লুপ চালানো হচ্ছে
for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k) # K এর বর্তমান মান দিয়ে মডেল প্রস্তুত করা হচ্ছে
    knn.fit(X_train, y_train) # ট্রেইনিং ডেটা দিয়ে মডেলকে শেখানো হচ্ছে
    score = knn.score(X_test, y_test)# টেস্টিং ডেটা দিয়ে মডেলের অ্যাকুরেসি বের করা হচ্ছে
    accuracies.append(score)  # পাওয়া স্কোরটি লিস্টে যুক্ত করা হচ্ছে
print(accuracies)# সবগুলো স্কোরের লিস্ট প্রিন্ট করা হচ্ছে
print(len(accuracies))# লিস্টে কতগুলো স্কোর আছে তা দেখা হচ্ছে (এখানে ৫০ হবে)
mx_accuracy = max(accuracies)# সবচেয়ে বেশি বা সর্বোচ্চ অ্যাকুরেসি বের করা হচ্ছে
print(mx_accuracy)# সর্বোচ্চ অ্যাকুরেসি প্রিন্ট করা হচ্ছে
best_k_index = accuracies.index(mx_accuracy)# সর্বোচ্চ অ্যাকুরেসি লিস্টের কত নম্বর পজিশনে (index) আছে তা বের করা হচ্ছে
best_k = k_values[best_k_index]# সবচেয়ে ভালো ফলাফল দেওয়া K এর মানটি খুঁজে বের করা হচ্ছে
print(best_k)# সেরা K এর মানটি প্রিন্ট করা হচ্ছে



# Dictionary

# বিভিন্ন মেশিন লার্নিং মডেল ও তাদের প্যারামিটারগুলো সংরক্ষণের জন্য একটি ডিকশনারি তৈরি করা হচ্ছে
model_configs = {
    "KNN": {                                     # এটি KNN মডেলের সেটিংস
        "model": KNeighborsClassifier,           # মডেল হিসেবে KNeighborsClassifier ক্লাসটি রাখা হচ্ছে
        "params": [3, 5, 11]                     # চেক করার জন্য K এর বিভিন্ন মান (৩, ৫ এবং ১১)
    },
    "RandomForest": {                            # এটি Random Forest মডেলের সেটিংস
        "model": RandomForestClassifier,         # মডেল হিসেবে RandomForestClassifier ক্লাসটি রাখা হচ্ছে
        "params": [10, 50, 100]                  # চেক করার জন্য গাছের (trees) সংখ্যা বা প্যারামিটার
    }
}

import pandas as pd                              # ডেটা নিয়ে কাজ করার জন্য 'pandas' লাইব্রেরি ইমপোর্ট করা হচ্ছে

# মডেলগুলোর ফলাফল (রেজাল্ট) সংরক্ষণের জন্য আরেকটি ডিকশনারি তৈরি করা হচ্ছে
ml_results = {
    "Model_Name": ["KNN", "RandomForest", "LogisticReg"],  # ব্যবহৃত ৩টি মডেলের নাম
    "Best_K": [5, 100, None],                              # প্রতিটি মডেলের সেরা প্যারামিটার (লজিস্টিক রিগ্রেশনে এটি প্রযোজ্য নয়, তাই None)
    "Accuracy": [0.942, 0.965, 0.910],                     # মডেলগুলোর অ্যাকুরেসি বা নির্ভুলতার পরিমাণ
    "Train_Time_Sec": [0.02, 1.45, 0.08]                   # মডেলগুলো ট্রেইন হতে কত সেকেন্ড সময় লেগেছে
}

# ডিকশনারিটিকে একটি পান্ডাস ডেটাফ্রেমে (সহজ কথায়, একটি সুন্দর টেবিলে) রূপান্তর করা হচ্ছে
df = pd.DataFrame(ml_results)

# ডেটাফ্রেম বা টেবিলটির প্রথম ৫টি সারি (row) দেখার জন্য এই কমান্ডটি ব্যবহার করা হচ্ছে
df.head()
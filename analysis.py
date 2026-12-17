import pandas as pd
import matplotlib.pyplot as plt

a = pd.read_csv('Data/GooglePlayStoreData.csv')
a = a.rename(columns={'App': 'Name'})
a = a[['Name', 'Category', 'Rating', 'Installs', 'Reviews', 'Type']]
a = a.dropna()

a['Installs'] = a['Installs'].astype(str)
b = list(a['Installs'])
for c in range(len(b)):
    b[c] = b[c].replace('+', '')
    b[c] = b[c].replace(',', '')
    if b[c] == 'Varies with device':
        b[c] = '0'

a['Installs'] = b
a['Installs'] = a['Installs'].astype(int)
a['Reviews'] = a['Reviews'].astype(int)
a = a[a['Reviews'] > 1000]
a = a.drop_duplicates()

d = list(a['Category'].unique())
e = {}
f = {}
g = {}
for h in d:
    al = a[a['Category'] == h]
    e[h] = len(al)
    f[h] = al['Installs'].sum()
    g[h] = al['Rating'].mean()

i = ''
j = 0
for h in e:
    if e[h] > j:
        j = e[h]
        i = h

k = ''
l = 0
for h in f:
    if f[h] > l:
        l = f[h]
        k = h

m = ''
n = 0
for h in g:
    if g[h] > n:
        n = g[h]
        m = h

a = a.sort_values(by='Rating', ascending=False)
o = a.head(10)
p = pd.DataFrame(list(f.items()), columns=['Category', 'Installs'])
p = p.sort_values(by='Installs', ascending=False)
q = p.head(10)

r = 0
s = 0
for t in a['Type']:
    if t == 'Free':
        r = r + 1
    elif t == 'Paid':
        s = s + 1

u = pd.read_csv('Data/AppStoreData.csv')
u = u.rename(columns={'track_name': 'Name', 'prime_genre': 'Category', 'user_rating': 'Rating', 'rating_count_tot': 'Reviews', 'price': 'Price'})
u = u[['Name', 'Category', 'Rating', 'Reviews', 'Price']]
u = u.dropna()
u = u[u['Reviews'] > 1000]
u = u.drop_duplicates()

v = list(u['Category'].unique())
w = {}
x = {}
y = {}
for h in v:
    al = u[u['Category'] == h]
    w[h] = len(al)
    x[h] = al['Reviews'].sum()
    y[h] = al['Rating'].mean()

z = ''
aa = 0
for h in w:
    if w[h] > aa:
        aa = w[h]
        z = h

ab = ''
ac = 0
for h in x:
    if x[h] > ac:
        ac = x[h]
        ab = h

ad = ''
ae = 0
for h in y:
    if y[h] > ae:
        ae = y[h]
        ad = h

u = u.sort_values(by='Rating', ascending=False)
af = u.head(10)
ag = pd.DataFrame(list(x.items()), columns=['Category', 'Reviews'])
ag = ag.sort_values(by='Reviews', ascending=False)
ah = ag.head(10)

ai = 0
aj = 0
for ak in u['Price']:
    if ak == 0:
        ai = ai + 1
    else:
        aj = aj + 1

while True:
    print()
    print('MAIN MENU')
    print('1. Google Play Store Analysis')
    print('2. Apple App Store Analysis')
    print('3. Google Play Store Graphs')
    print('4. Apple App Store Graphs')
    print('5. Display First Five Records')
    print('6. Exit')

    am = input('Enter your choice: ')

    if am == '1':
        while True:
            print()
            print('GOOGLE PLAY STORE ANALYSIS')
            print('1. Display all records')
            print('2. Top 10 apps by rating')
            print('3. Category with most apps')
            print('4. Category with most installs')
            print('5. Category with highest average rating')
            print('6. Top 10 categories by installs')
            print('7. Free and paid apps')
            print('8. Back to Main Menu')
            an = input('Enter your choice: ')

            if an == '1':
                print(a)
            elif an == '2':
                print(o[['Name', 'Category', 'Rating', 'Reviews']])
            elif an == '3':
                print('Category with most apps:', i)
                print('Number of apps:', j)
            elif an == '4':
                print('Category with most installs:', k)
                print('Total installs:', l)
            elif an == '5':
                print('Category with highest average rating:', m)
                print('Average rating:', n)
            elif an == '6':
                print(q)
            elif an == '7':
                print('Free apps:', r)
                print('Paid apps:', s)
            elif an == '8':
                break
            else:
                print('Invalid choice')

    elif am == '2':
        while True:
            print()
            print('APPLE APP STORE ANALYSIS')
            print('1. Display all records')
            print('2. Top 10 apps by rating')
            print('3. Category with most apps')
            print('4. Category with most reviews')
            print('5. Category with highest average rating')
            print('6. Top 10 categories by reviews')
            print('7. Free and paid apps')
            print('8. Back to Main Menu')
            an = input('Enter your choice: ')

            if an == '1':
                print(u)
            elif an == '2':
                print(af[['Name', 'Category', 'Rating', 'Reviews']])
            elif an == '3':
                print('Category with most apps:', z)
                print('Number of apps:', aa)
            elif an == '4':
                print('Category with most reviews:', ab)
                print('Total reviews:', ac)
            elif an == '5':
                print('Category with highest average rating:', ad)
                print('Average rating:', ae)
            elif an == '6':
                print(ah)
            elif an == '7':
                print('Free apps:', ai)
                print('Paid apps:', aj)
            elif an == '8':
                break
            else:
                print('Invalid choice')

    elif am == '3':
        while True:
            print()
            print('GOOGLE PLAY STORE GRAPHS')
            print('1. Top 10 apps by rating')
            print('2. Popular categories by installs')
            print('3. Rating distribution')
            print('4. Category installs line graph')
            print('5. Free vs Paid apps')
            print('6. Back to Main Menu')
            an = input('Enter your choice: ')

            if an == '1':
                plt.barh(o['Name'], o['Rating'])
                plt.title('Google Play Store: Top 10 Apps by Rating')
                plt.xlabel('Rating')
                plt.ylabel('App Name')
                plt.show()
            elif an == '2':
                plt.bar(q['Category'], q['Installs'])
                plt.title('Google Play Store: Popular Categories')
                plt.xlabel('Category')
                plt.ylabel('Total Installs')
                plt.xticks(rotation=45)
                plt.show()
            elif an == '3':
                plt.hist(a['Rating'], bins=10)
                plt.title('Google Play Store: Rating Distribution')
                plt.xlabel('Rating')
                plt.ylabel('Number of Apps')
                plt.show()
            elif an == '4':
                plt.plot(q['Category'], q['Installs'], marker='o')
                plt.title('Google Play Store: Category Installs')
                plt.xlabel('Category')
                plt.ylabel('Total Installs')
                plt.xticks(rotation=45)
                plt.show()
            elif an == '5':
                plt.bar(['Free', 'Paid'], [r, s])
                plt.title('Google Play Store: Free vs Paid Apps')
                plt.xlabel('App Type')
                plt.ylabel('Number of Apps')
                plt.show()
            elif an == '6':
                break
            else:
                print('Invalid choice')

    elif am == '4':
        while True:
            print()
            print('APPLE APP STORE GRAPHS')
            print('1. Top 10 apps by rating')
            print('2. Popular categories by reviews')
            print('3. Rating distribution')
            print('4. Category reviews line graph')
            print('5. Free vs Paid apps')
            print('6. Back to Main Menu')
            an = input('Enter your choice: ')

            if an == '1':
                plt.barh(af['Name'], af['Rating'])
                plt.title('Apple App Store: Top 10 Apps by Rating')
                plt.xlabel('Rating')
                plt.ylabel('App Name')
                plt.show()
            elif an == '2':
                plt.bar(ah['Category'], ah['Reviews'])
                plt.title('Apple App Store: Popular Categories')
                plt.xlabel('Category')
                plt.ylabel('Total Reviews')
                plt.xticks(rotation=45)
                plt.show()
                
            elif an == '3':
                plt.hist(u['Rating'], bins=10)
                plt.title('Apple App Store: Rating Distribution')
                plt.xlabel('Rating')
                plt.ylabel('Number of Apps')
                plt.tight_layout()
                plt.show()
                plt.close()
            elif an == '4':
                plt.plot(ah['Category'], ah['Reviews'], marker='o')
                plt.title('Apple App Store: Category Reviews')
                plt.xlabel('Category')
                plt.ylabel('Total Reviews')
                plt.xticks(rotation=45)
                plt.show()
               
            elif an == '5':
                plt.bar(['Free', 'Paid'], [ai, aj])
                plt.title('Apple App Store: Free vs Paid Apps')
                plt.xlabel('App Type')
                plt.ylabel('Number of Apps')
                plt.show()
            elif an == '6':
                break
            else:
                print('Invalid choice')

    elif am == '5':
        print()
        print('GOOGLE PLAY STORE DATA')
        print(a.head())
        print()
        print('APPLE APP STORE DATA')
        print(u.head())

    elif am == '6':
        print('Thank you for using the project!')
        break

    else:
        print('Invalid choice. Please try again.')

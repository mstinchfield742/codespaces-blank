{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 48,
   "id": "6a97ada9-765f-4483-ab94-78c50ac46c25",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "      fixed acidity  volatile acidity  citric acid  residual sugar  chlorides  \\\n",
      "0               7.4             0.700         0.00             1.9      0.076   \n",
      "1               7.8             0.880         0.00             2.6      0.098   \n",
      "2               7.8             0.760         0.04             2.3      0.092   \n",
      "3              11.2             0.280         0.56             1.9      0.075   \n",
      "4               7.4             0.700         0.00             1.9      0.076   \n",
      "...             ...               ...          ...             ...        ...   \n",
      "1594            6.2             0.600         0.08             2.0      0.090   \n",
      "1595            5.9             0.550         0.10             2.2      0.062   \n",
      "1596            6.3             0.510         0.13             2.3      0.076   \n",
      "1597            5.9             0.645         0.12             2.0      0.075   \n",
      "1598            6.0             0.310         0.47             3.6      0.067   \n",
      "\n",
      "      free sulfur dioxide  total sulfur dioxide  density    pH  sulphates  \\\n",
      "0                    11.0                  34.0  0.99780  3.51       0.56   \n",
      "1                    25.0                  67.0  0.99680  3.20       0.68   \n",
      "2                    15.0                  54.0  0.99700  3.26       0.65   \n",
      "3                    17.0                  60.0  0.99800  3.16       0.58   \n",
      "4                    11.0                  34.0  0.99780  3.51       0.56   \n",
      "...                   ...                   ...      ...   ...        ...   \n",
      "1594                 32.0                  44.0  0.99490  3.45       0.58   \n",
      "1595                 39.0                  51.0  0.99512  3.52       0.76   \n",
      "1596                 29.0                  40.0  0.99574  3.42       0.75   \n",
      "1597                 32.0                  44.0  0.99547  3.57       0.71   \n",
      "1598                 18.0                  42.0  0.99549  3.39       0.66   \n",
      "\n",
      "      alcohol  quality  \n",
      "0         9.4        5  \n",
      "1         9.8        5  \n",
      "2         9.8        5  \n",
      "3         9.8        6  \n",
      "4         9.4        5  \n",
      "...       ...      ...  \n",
      "1594     10.5        5  \n",
      "1595     11.2        6  \n",
      "1596     11.0        6  \n",
      "1597     10.2        5  \n",
      "1598     11.0        6  \n",
      "\n",
      "[1599 rows x 12 columns]\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "\n",
    "# Download latest version\n",
    "df=pd.read_csv('winequality-red.csv', delimiter =\";\")\n",
    "print(df)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 49,
   "id": "f339339f-8418-425a-96a3-fb05ad4f80f7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "<bound method NDFrame.describe of       fixed acidity  volatile acidity  citric acid  residual sugar  chlorides  \\\n",
       "0               7.4             0.700         0.00             1.9      0.076   \n",
       "1               7.8             0.880         0.00             2.6      0.098   \n",
       "2               7.8             0.760         0.04             2.3      0.092   \n",
       "3              11.2             0.280         0.56             1.9      0.075   \n",
       "4               7.4             0.700         0.00             1.9      0.076   \n",
       "...             ...               ...          ...             ...        ...   \n",
       "1594            6.2             0.600         0.08             2.0      0.090   \n",
       "1595            5.9             0.550         0.10             2.2      0.062   \n",
       "1596            6.3             0.510         0.13             2.3      0.076   \n",
       "1597            5.9             0.645         0.12             2.0      0.075   \n",
       "1598            6.0             0.310         0.47             3.6      0.067   \n",
       "\n",
       "      free sulfur dioxide  total sulfur dioxide  density    pH  sulphates  \\\n",
       "0                    11.0                  34.0  0.99780  3.51       0.56   \n",
       "1                    25.0                  67.0  0.99680  3.20       0.68   \n",
       "2                    15.0                  54.0  0.99700  3.26       0.65   \n",
       "3                    17.0                  60.0  0.99800  3.16       0.58   \n",
       "4                    11.0                  34.0  0.99780  3.51       0.56   \n",
       "...                   ...                   ...      ...   ...        ...   \n",
       "1594                 32.0                  44.0  0.99490  3.45       0.58   \n",
       "1595                 39.0                  51.0  0.99512  3.52       0.76   \n",
       "1596                 29.0                  40.0  0.99574  3.42       0.75   \n",
       "1597                 32.0                  44.0  0.99547  3.57       0.71   \n",
       "1598                 18.0                  42.0  0.99549  3.39       0.66   \n",
       "\n",
       "      alcohol  quality  \n",
       "0         9.4        5  \n",
       "1         9.8        5  \n",
       "2         9.8        5  \n",
       "3         9.8        6  \n",
       "4         9.4        5  \n",
       "...       ...      ...  \n",
       "1594     10.5        5  \n",
       "1595     11.2        6  \n",
       "1596     11.0        6  \n",
       "1597     10.2        5  \n",
       "1598     11.0        6  \n",
       "\n",
       "[1599 rows x 12 columns]>"
      ]
     },
     "execution_count": 49,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "df.describe"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 91,
   "id": "fdb17591-3a4d-49ef-a615-e5652ed54e45",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[[1.         0.01373164]\n",
      " [0.01373164 1.        ]]\n"
     ]
    }
   ],
   "source": [
    "# Calculate the correlation between quality and ph \n",
    "correlation_fa = np.corrcoef(df['fixed acidity'], df['quality'])\n",
    "correlation_va = np.corrcoef(df['volatile acidity'], df['quality'])\n",
    "correlation_ca = np.corrcoef(df['citric acid'], df['quality'])\n",
    "correlation_rs = np.corrcoef(df['residual sugar'], df['quality'])\n",
    "correlation_c = np.corrcoef(df['chlorides'], df['quality'])\n",
    "correlation_fsd = np.corrcoef(df['free sulfur dioxide'], df['quality'])\n",
    "correlation_tsd = np.corrcoef(df['total sulfur dioxide'], df['quality'])\n",
    "correlation_d = np.corrcoef(df['density'], df['quality'])\n",
    "correlation_ph = np.corrcoef(df['pH'], df['quality'])\n",
    "correlation_s = np.corrcoef(df['sulphates'], df['quality'])\n",
    "correlation_a = np.corrcoef(df['alcohol'], df['quality'])\n",
    "print(correlation_rs)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 94,
   "id": "8624811e-7137-4f39-9e48-20003392b79a",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAqYAAAIhCAYAAACcznj/AAAAOXRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjUuMiwgaHR0cHM6Ly9tYXRwbG90bGliLm9yZy8qNh9FAAAACXBIWXMAAA9hAAAPYQGoP6dpAABbvElEQVR4nO3deXwU9f3H8fcm2VyERALEBMMRQdCAqIgUUE6NQBDw1lIOpUV+olWrouJFEJXDFm1FrVIEFfFoq1YBQayAUK4gomIoiE04BIwQSICQZJPM7w/MyiZ7TJLd7CR5PR8PHro73/3Odz4zO/PO7OyszTAMQwAAAECQhQR7AAAAAIBEMAUAAIBFEEwBAABgCQRTAAAAWALBFAAAAJZAMAUAAIAlEEwBAABgCQRTAAAAWALBFAAAAJZAMAXg9I9//EM2m03vvPNOlWkXXHCBbDabli9fXmVa+/bt1a1bN0nSqlWrZLPZtGrVqkAP16Nly5Zp6NChatmypSIiItSmTRvdeuut2rFjR53Mv3///urfv7/LczabTRkZGc7HWVlZysjIUE5OTp2MKRCuvfZa2Ww23XnnnW6nB3pbWLBggWw2mzZv3uy3Pm+55Ra1a9fOb/0BqB6CKQCn/v37y2azaeXKlS7P5+Xl6ZtvvlGTJk2qTNu3b5/+97//acCAAZKkbt26af369c6gWtceeOABDRkyROXl5XrxxRe1YsUKPf7449q4caMuuugiLV68OCjjWr9+vX73u985H2dlZWnq1Kn1Npjm5uY6a/nmm2+qqKgoyCMC0BAQTAE4tWjRQl26dKlyhmv16tUKCwvTb3/72yrBtOJxRTCNjY1Vz549FRsbWydjPt1bb72lZ555Rrfffrs+/vhj3XDDDerbt69+97vfKTMzU6mpqRo5cqT27NlT52Pr2bOnkpOT63y+gfL666/L4XBo6NChOnr0qN57771gDwlAA0AwBeBiwIAB2rFjhw4cOOB8btWqVbrkkkuUnp6uL774QseOHXOZFhoaqj59+jgfV/749pZbblFMTIx27dql9PR0xcTEqHXr1rrvvvtUXFzsMv+SkhI9+eSTOvfccxUREaGWLVvq1ltv1U8//eRz7E899ZSaNWumP/7xj1WmNWnSRM8//7yOHTum5557zvm8u4/dK8Zc+SPdqVOn6le/+pXi4+MVGxurbt26ad68eTIMw+fYTv8of8GCBbrhhhsknaq3zWaTzWbTggULNG3aNIWFhWnv3r1V+hg3bpyaN2/u8ezkc889J5vNpl27dlWZ9uCDDyo8PFyHDh2SJH355Ze66qqrlJCQoIiICLVq1UpDhw7Vvn37fC6LJL366qs688wz9dprrykqKkqvvvqqqddJ0saNGzVs2DA1b95ckZGRat++ve655x6XNmvXrtXll1+upk2bKjo6Wr1799aSJUvc9nfs2DHdfvvtatGihZo3b65rr71W+/fvd2lTXl6uWbNmOberhIQEjRkzxvTyAqgbBFMALirOfJ4eLFeuXKl+/frp0ksvlc1m05o1a1ymdevWTXFxcV77dTgcGj58uC6//HL961//0rhx4/Tss89q5syZzjbl5eUaMWKEZsyYoZEjR2rJkiWaMWOGVqxYof79++vkyZMe+z9w4IC+/fZbXXnllYqOjnbbplevXkpISHB7nawZOTk5mjBhgt5991299957uvbaa/X73/9e06ZNq1Y/Q4cO1dNPPy1JeuGFF7R+/XqtX79eQ4cO1YQJExQWFqaXX37Z5TV5eXl6++239dvf/laRkZFu+x01apTCw8O1YMECl+fLysq0cOFCDRs2TC1atNCJEyeUlpamH3/8US+88IJWrFih5557Tm3atHH5o8OTdevWafv27RozZoyaN2+u6667Tp999pmys7N9vnb58uXq06eP9uzZo9mzZ+vjjz/Wo48+qh9//NHZZvXq1Ro4cKDy8/M1b948vfXWW2ratKmGDRvm9vrn3/3ud7Lb7Vq0aJFmzZqlVatWadSoUS5tbr/9dj344INKS0vThx9+qGnTpmnZsmXq3bu3M6wDsAADAE6Tl5dnhISEGLfddpthGIZx6NAhw2azGcuWLTMMwzB69Ohh3H///YZhGMaePXsMScYDDzzgfP3KlSsNScbKlSudz40dO9aQZLz77rsu80pPTzc6derkfPzWW28Zkox//vOfLu0yMzMNScaLL77ocdwbNmwwJBkPPfSQ1+X71a9+ZTRp0sT5uF+/fka/fv2qtBs7dqzRtm1bj/2UlZUZDofDeOKJJ4zmzZsb5eXlXvuUZEyZMsX5+O9//3uVOp0+74SEBKO4uNj53MyZM42QkBAjOzvb6/Jde+21RnJyslFWVuZ8bunSpYYk46OPPjIMwzA2b95sSDI++OAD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d911V7CH0qAMGTJEb775pj777DP96U9/UmZmpgYOHKji4uKAzTMsYD3D0t544w2NGzdOZ511lkJDQ9WtWzeNHDlSW7ZsCfbQGhybzeby2DCMKs8BVuNwOHTzzTervLxcL774YrCH02AMGDBAW7du1aFDhzR37lzdeOON2rhxoxISEoI9tHrriy++0J///Gdt2bKFfauf3XTTTc7/79Kli7p37662bdtqyZIluvbaawMyT86YNlLt27fX6tWrdfz4ce3du1ebNm2Sw+FQSkpKsIfWYCQmJkpSlbOjubm5Vc6iAlbicDh04403Kjs7WytWrOBsqR81adJEHTp0UM+ePTVv3jyFhYVp3rx5wR5WvbZmzRrl5uaqTZs2CgsLU1hYmHbv3q377rtP7dq1C/bwGpSkpCS1bdtW3333XcDmQTBt5Jo0aaKkpCQdOXJEy5cv14gRI4I9pAYjJSVFiYmJWrFihfO5kpISrV69Wr179w7iyADPKkLpd999p08//VTNmzcP9pAaNMMwAvqxaGMwevRoff3119q6davzX6tWrTRp0iQtX7482MNrUA4fPqy9e/cqKSkpYPPgo/xGavny5TIMQ506ddKuXbs0adIkderUSbfeemuwh1avHD9+XLt27XI+zs7O1tatWxUfH682bdronnvu0dNPP61zzjlH55xzjp5++mlFR0dr5MiRQRy19fmqa15envbs2eO8v+aOHTsknTpLXXGmGu55q22rVq10/fXXa8uWLVq8eLHKysqcZ/zj4+MVHh4erGHXC95q27x5cz311FMaPny4kpKSdPjwYb344ovat2+fbrjhhiCOun7wtU+o/AeU3W5XYmKiOnXqVNdDrVe81TU+Pl4ZGRm67rrrlJSUpJycHD388MNq0aKFrrnmmsANqk7vAQDLeOedd4yzzz7bCA8PNxITE4077rjDOHr0aLCHVe+sXLnSkFTl39ixYw3DOHXLqClTphiJiYlGRESE0bdvX+Obb74J7qDrAV91nT9/vtvpU6ZMCeq46wNvta24/Za7fytXrgz20C3PW21PnjxpXHPNNUarVq2M8PBwIykpyRg+fLixadOmYA+7XvC1T6iM20WZ462uhYWFxpVXXmm0bNnSsNvtRps2bYyxY8cae/bsCeiYbIZhGAFLvQAAAIBJXGMKAAAASyCYAgAAwBIIpgAAALAEgikAAAAsgWAKAAAASyCYAgAAwBIIpgAAALAEgikAAAAsgWAKAH62atUq2Ww2HT161FL92Ww2ffDBB34ZEwAEAsEUAGpo3bp1Cg0N1eDBg4M9FABoEAimAFBDr776qn7/+99r7dq12rNnT7CHAwD1HsEUAGrgxIkTevfdd3X77bfrqquu0oIFC7y2/89//qN+/fopOjpazZo106BBg3TkyBFJUnFxse666y4lJCQoMjJSl112mTIzM6v08cUXX6h79+6Kjo5W7969tWPHDpfpL730ktq3b6/w8HB16tRJb7zxht+WFwDqAsEUAGrgnXfeUadOndSpUyeNGjVK8+fPl2EYbttu3bpVl19+uTp37qz169dr7dq1GjZsmMrKyiRJDzzwgP75z3/qtdde05YtW9ShQwcNGjRIeXl5Lv088sgj+tOf/qTNmzcrLCxM48aNc057//33dffdd+u+++7Ttm3bNGHCBN16661auXJl4IoAAH5mMzztSQEAHl166aW68cYbdffdd6u0tFRJSUl66623dMUVV2jVqlUaMGCAjhw5ojPOOEMjR47Unj17tHbt2ir9nDhxQs2aNdOCBQs0cuRISZLD4VC7du10zz33aNKkSc7+Pv30U11++eWSpKVLl2ro0KE6efKkIiMjdemll6pz58565ZVXnH3feOONOnHihJYsWSLp1Jef3n//fV199dWBLxAA1ABnTAGgmnbs2KFNmzbp5ptvliSFhYXppptu0quvvuq2fcUZU3e+//57ORwOXXrppc7n7Ha7evTooe3bt7u07dq1q/P/k5KSJEm5ubmSpO3bt7v0IZ0Kz5X7AAArCwv2AACgvpk3b55KS0t11llnOZ8zDEN2u9153ejpoqKiPPZV8aGVzWar8nzl5+x2u/P/K6aVl5dXec5bHwBgZZwxBYBqKC0t1euvv64//elP2rp1q/PfV199pbZt2+rNN9+s8pquXbvq3//+t9v+OnTooPDwcJeP+R0OhzZv3qzzzjvP9LjOO++8KpcKrFu3rlp9AECwccYUAKph8eLFOnLkiH77298qLi7OZdr111+vefPm6dlnn3V5fvLkyTr//PM1ceJE/d///Z/Cw8O1cuVK3XDDDWrRooVuv/12TZo0SfHx8WrTpo1mzZqlwsJC/fa3vzU9rkmTJunGG29Ut27ddPnll+ujjz7Se++9p08//dQvyw0AdYEzpgBQDfPmzdMVV1xRJZRK0nXXXaetW7dqy5YtLs937NhRn3zyib766iv16NFDvXr10r/+9S+FhZ06NzBjxgxdd911Gj16tLp166Zdu3Zp+fLlatasmelxXX311frzn/+sZ555Rp07d9bLL7+s+fPnq3///rVaXgCoS3wrHwAAAJbAGVMAAABYAsEUAAAAlkAwBQAAgCUQTAEAAGAJBFMAAABYAsEUAAAAlkAwBQAAgCUQTAEAAGAJBFMAAABYAsEUAAAAlkAwBQAAgCX8P4tPKj+trEChAAAAAElFTkSuQmCC\n",
      "text/plain": [
       "<Figure size 800x600 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "import numpy as np \n",
    "\n",
    "\n",
    "x = df[\"alcohol\"]\n",
    "y = df[\"quality\"]\n",
    "\n",
    "\n",
    "plt.figure(figsize=(8, 6))\n",
    "plt.scatter(x, y)\n",
    "plt.xlabel(\"Alcohol\")\n",
    "plt.ylabel(\"Quality\")\n",
    "plt.title(\"Wine Quality vs Alcohol\")\n",
    "plt.grid(True)\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": "null",
   "id": "3116c5b3-754d-4bbd-a8e0-8193d2539c1e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.9.13"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

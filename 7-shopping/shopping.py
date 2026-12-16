"""K-nearest-neighbor classifier for online shopping purchase prediction."""
import csv, sys
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix
MONTHS = ["Jan","Feb","Mar","Apr","May","June","Jul","Aug","Sep","Oct","Nov","Dec"]
def load_data(filename):
    evidence, labels = [], []
    with open(filename, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            evidence.append([
                int(row["Administrative"]), float(row["Administrative_Duration"]),
                int(row["Informational"]), float(row["Informational_Duration"]),
                int(row["ProductRelated"]), float(row["ProductRelated_Duration"]),
                float(row["BounceRates"]), float(row["ExitRates"]), float(row["PageValues"]),
                int(row["SpecialDay"]), MONTHS.index(row["Month"]), int(row["OperatingSystems"]),
                int(row["Browser"]), int(row["Region"]), int(row["TrafficType"]),
                1 if row["VisitorType"]=="Returning_Visitor" else 0,
                1 if row["Weekend"]=="TRUE" else 0
            ])
            labels.append(1 if row["Revenue"]=="TRUE" else 0)
    return evidence, labels
def train_model(evidence, labels):
    model=KNeighborsClassifier(n_neighbors=1)
    model.fit(evidence, labels)
    return model
def evaluate(labels, predictions):
    tn, fp, fn, tp = confusion_matrix(labels,predictions,labels=[0,1]).ravel()
    sensitivity=tp/(tp+fn) if tp+fn else 0
    specificity=tn/(tn+fp) if tn+fp else 0
    return sensitivity,specificity
def main():
    if len(sys.argv)!=2: sys.exit("Usage: python shopping.py data.csv")
    x,y=load_data(sys.argv[1]); x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.4)
    model=train_model(x_train,y_train); print(evaluate(y_test,model.predict(x_test)))
if __name__=="__main__": main()

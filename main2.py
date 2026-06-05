import day_04.LR
import numpy as np

class Linear_Regression:

    def __init__(self):
        self.slope=0
        self.intercept = 0

    
    def train_model(self,xi,yi):
        arr_x = np.array(xi)
        arr_y = np.array(yi)
        self.groundtruth = arr_y
        self.check_lst = xi
        xy_bar = np.mean((arr_x*arr_y))
        xi_bar = np.mean(arr_x)
        xi_sqr_bar = np.mean((arr_x*arr_x))
        yi_bar = np.mean(arr_y)
        self.slope = round((xy_bar - (xi_bar * yi_bar) ) / (xi_sqr_bar - (xi_bar * xi_bar)),2)
        self.intercept = yi_bar - (self.slope * xi_bar)

    def show_parameters(self):
        print(f"Slope =  {self.slope}")
        print(f"Intercept = {round(self.intercept,2)}")

    def predict(self,lst):
        lst2=[]
        for x in lst:
            y = self.intercept + (self.slope*x)
            lst2.append(round(float(y),1))
        return lst2

    def evaluate(self):
        prdc = np.array( self.predict(self.check_lst))
        temp =  np.sum(self.groundtruth)
        prdc_sum = np.sum(prdc)
        per =  ((temp -  (temp - prdc_sum)) / temp)*100
        # per = (( temp - (( temp )- (np.sum(prdc)))) / temp)*100
        print(f"The Accuracy of the model is: {per} %") 
        

# c1 = Linear_Regression()

# xi = [1,2,3,4,5]
# yi = [1.2,1.8,2.6,3.2,3.8]

# c1.train_model(xi,yi)
# c1.show_parameters()
# print(c1.predict(xi))

# c1.evaluate()
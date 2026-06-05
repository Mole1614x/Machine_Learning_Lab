
import numpy as np

# xi = [1,2,3,4,5]
# yi = [1.2,1.8,2.6,3.2,3.8]
# arr_x = np.array(xi)
# arr_y = np.array(yi)



def l_r(lst):
    # xi = [1,2,3,4,5]
    # yi = [1.2,1.8,2.6,3.2,3.8]
    # arr_x = np.array(xi)
    # arr_y = np.array(yi)
    # list2 = []

    for x in lst:

        xy_bar = np.mean((arr_x*arr_y))

        xi_bar = np.mean(arr_x)

        xi_sqr_bar = np.mean((arr_x*arr_x))

        yi_bar = np.mean(arr_y)

        a_one = round((xy_bar - (xi_bar * yi_bar) ) / (xi_sqr_bar - (xi_bar * xi_bar)),2)

        a_not = yi_bar - (a_one * xi_bar)

        y = a_not + (a_one*x)

        list2.append(float(round(y,2)))

    return list2

# lst = [7,11]
# print(l_r(lst))
import xarray
import numpy
from util import fldmean
from util import significance_trend
import matplotlib 
import matplotlib.pyplot as pyplot

def temperature_mean_analysis_from_yearly_file(filename, model):
    
# temperature_mean_analysis_from_yearly_file is a function that extracts the data from a file whose relative path is the input "filename", then it selects the data with the coordinates of Argentina (at least those we have decided that represent Argentina), it represents the data on a plot, it does a significance test over the data and it represents (if the significance test went well) the line showing the increase or decrease in temperature over the years over the same plot aforementioned. Lastly, it saves the figure produced in the "figures" folder.

# Input list:
# - filename: relative path of the file from which we want to extrapolate the data - string
# - model: name of the model whose data we want to analyse - string
    
    # Opening the file and extrapolating the data
    data = xarray.open_dataset(filename)
    
    # The temperature data is contained inside the 'tas' variable inside the CMIP models
    temperature_data = data.tas
    
    # Argentina has a latitude comprised between -55 and -20, while its longitude is from 286 to 304
    # (considering a dataset which spans from 0 to 360 and not from -180 to 180)
    argentinian_temperature_data = temperature_data.sel(lat = slice(-55, -20), lon = slice(286, 304))
    
    # Computing the mean of the temperature over longitude and latitude with the function provided by the Professor
    argentinian_temperature_data_weighted_mean = fldmean(argentinian_temperature_data)
    
    # Representing the data with some detail added for aesthetic reasons
    with matplotlib.rc_context({"font.family" : "serif"}):
        argentinian_temperature_data_weighted_mean.plot(color = 'navy', linewidth = 0.75);
        pyplot.title(model + " - Mean temperature over Argentina");
        pyplot.xlabel("Time [$years$]");
        pyplot.ylabel("Temperature [$K$]");
    
    # Doing the significance test over the data
    a, p = significance_trend(argentinian_temperature_data_weighted_mean)
    
    # Representing the regression line if the siginificance test went well
    if p < 0.05:
        points = range(len(argentinian_temperature_data_weighted_mean.time))
        slope, y_intercept = numpy.polyfit(points, argentinian_temperature_data_weighted_mean, 1)
        pyplot.plot(argentinian_temperature_data_weighted_mean.time, points * slope +  y_intercept, '-.', 
                color = '#AE0D1A', linewidth = 1.5);
    
    # Extracting the years of the first and the last datum reported to create a correct path to save the figure
    string_first_date = str(temperature_data.isel(lat = 0, lon = 0, time = 0).time.data)
    first_year = string_first_date[0:4]
    string_last_date = str(temperature_data.isel(lat = 0, lon = 0, time = -1).time.data)
    last_year = string_last_date[0:4]
    
    # Saving the figure
    pyplot.savefig("figures/temperature_analysis/" + model + "_temperature_increase_over_Argentina_" + 
                   first_year + "_" + last_year + ".png", dpi = 240);
    return





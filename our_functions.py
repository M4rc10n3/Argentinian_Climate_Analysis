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
    
    if model == "CanESM5" or model == "CESM2" or model == "CMCC-ESM2":
        data = data.convert_calendar("standard", use_cftime=False)
    
    # The temperature data is contained inside the 'tas' variable inside the CMIP models
    temperature_data = data.ts
    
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
    p_values = numpy.zeros(100)
    for iteration in range(100):
        a, p = significance_trend(argentinian_temperature_data_weighted_mean)
        p_values[iteration] = p
        
    p_value = p_values.mean()
    print(f"The mean p_value is: {p_value:.4f}")
    
    # Representing the regression line if the siginificance test went well
    if p_value < 0.05:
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
    pyplot.savefig("figures/temperature_analysis/cmip6/" + model + "_temperature_increase_over_Argentina_" + 
                   first_year + "_" + last_year + ".png", dpi = 240);
    return

def mean_relative_humidity_analysis_from_yearly_file(filename, model):
    
# temperature_mean_analysis_from_yearly_file is a function that extracts the data from a file whose relative path is the input "filename", then it selects the data with the coordinates of Argentina (at least those we have decided that represent Argentina), it represents the data on a plot, it does a significance test over the data and it represents (if the significance test went well) the line showing the increase or decrease in temperature over the years over the same plot aforementioned. Lastly, it saves the figure produced in the "figures" folder.

# Input list:
# - filename: relative path of the file from which we want to extrapolate the data - string
# - model: name of the model whose data we want to analyse - string
    
    # Opening the file and extrapolating the data
    data = xarray.open_dataset(filename)
    
    if model == "CanESM5" or model == "CESM2" or model == "CMCC-ESM2":
        data = data.convert_calendar("standard", use_cftime=False)
    
    # The temperature data is contained inside the 'tas' variable inside the CMIP models
    humidity_data = data.hurs
    
    # Argentina has a latitude comprised between -55 and -20, while its longitude is from 286 to 304
    # (considering a dataset which spans from 0 to 360 and not from -180 to 180)
    argentinian_humidity_data = humidity_data.sel(lat = slice(-55, -20), lon = slice(286, 304), time = slice("1979", "2020"))
    
    # Computing the mean of the temperature over longitude and latitude with the function provided by the Professor
    argentinian_humidity_data_weighted_mean = fldmean(argentinian_humidity_data)
    
    # Representing the data with some detail added for aesthetic reasons
    with matplotlib.rc_context({"font.family" : "serif"}):
        argentinian_humidity_data_weighted_mean.plot(color = 'navy', linewidth = 0.75);
        pyplot.title(model + " - Mean relative humidity over Argentina");
        pyplot.xlabel("Time [$years$]");
        pyplot.ylabel("Relative humidity [%]");
    
    # Doing the significance test over the data
    p_values = numpy.zeros(100)
    for iteration in range(100):
        a, p = significance_trend(argentinian_humidity_data_weighted_mean)
        p_values[iteration] = p
        
    p_value = p_values.mean()
    print(f"The mean p_value is: {p_value:.4f}")
    
    # Representing the regression line if the siginificance test went well
    if p_value < 0.05:
        points = range(len(argentinian_humidity_data_weighted_mean.time))
        slope, y_intercept = numpy.polyfit(points, argentinian_humidity_data_weighted_mean, 1)
        pyplot.plot(argentinian_humidity_data_weighted_mean.time, points * slope +  y_intercept, '-.', 
                color = '#AE0D1A', linewidth = 1.5);
    
    # Extracting the years of the first and the last datum reported to create a correct path to save the figure
    string_first_date = str(humidity_data.isel(lat = 0, lon = 0, time = 0).time.data)
    first_year = string_first_date[0:4]
    string_last_date = str(humidity_data.isel(lat = 0, lon = 0, time = -1).time.data)
    last_year = string_last_date[0:4]
    
    # Saving the figure
    pyplot.savefig("figures/relative_humidity_analysis/cmip6/" + model + "_humidity_decrease_over_Argentina_" + 
                   first_year + "_" + last_year + ".png", dpi = 240);
    return



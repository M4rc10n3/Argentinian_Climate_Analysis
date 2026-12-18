import xarray
import numpy
from util import fldmean
from util import significance_trend
from util import plotmap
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

def temperature_increase_CMIP6_plotmap(filename, model, title_plot, cmap_plot = "OrRd"):
    
    data = xarray.open_dataset(filename)
    temperature_data = data.ts
    
    argentinian_temperature_data = temperature_data.sel(lat = slice(-55, -20), lon = slice(286, 304))
    
    last_decade_argentinian_temperature_data = argentinian_temperature_data.sel(time = slice("2004", "2014"))
    first_decade_argentinian_temperature_data = argentinian_temperature_data.sel(time = slice("1979", "1989"))
    
    last_decade_argentinian_temperature_mean = last_decade_argentinian_temperature_data.mean(dim = "time")
    first_decade_argentinian_temperature_mean = first_decade_argentinian_temperature_data.mean(dim = "time")
    
    with matplotlib.rc_context({"font.family" : "serif"}):
        plotmap(last_decade_argentinian_temperature_mean - first_decade_argentinian_temperature_mean, 
                title = title_plot, national = True, proj = "mercator", 
                cmap = cmap_plot, clabel = "Temperature [$K$]", grid = None)
        
    pyplot.savefig("./figures/temperature_analysis/cmip6/bias_analysis/" + model + "_temperature_increase_1979-2014.png",
                  dpi = 240, transparent = False);
    
    pyplot.show();
    
    return



def mean_difference_models_CMIP6(data1, data2, data3, data4, data5, data6, 
                      title_plot = "Mean difference", cmap_plot = "Oranges", clabel_plot = "Quantity [unit of measure]",
                      saving_path = "./figures/mean_difference_ensemble_CMIP6.png", transparent_option = False):
    
    last_decade_data_mean1 = data1.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean2 = data2.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean3 = data3.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean4 = data4.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean5 = data5.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean6 = data6.sel(time = slice("2004", "2014")).mean(dim = "time")

    first_decade_data_mean1 = data1.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean2 = data2.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean3 = data3.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean4 = data4.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean5 = data5.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean6 = data6.sel(time = slice("1979", "1989")).mean(dim = "time")

    difference1 = last_decade_data_mean1 - first_decade_data_mean1
    difference2 = last_decade_data_mean2 - first_decade_data_mean2
    difference3 = last_decade_data_mean3 - first_decade_data_mean3
    difference4 = last_decade_data_mean4 - first_decade_data_mean4
    difference5 = last_decade_data_mean5 - first_decade_data_mean5
    difference6 = last_decade_data_mean6 - first_decade_data_mean6
    
    mean_difference = (difference1 + difference2 +
                       difference3 + difference4 +
                       difference5 + difference6) / 6.0

    with matplotlib.rc_context({"font.family" : "serif"}):
        plotmap(mean_difference, title = title_plot, national = True, 
                proj = "mercator", cmap = cmap_plot, clabel = clabel_plot, grid = None)
        
    pyplot.savefig(saving_path, dpi = 240, transparent = transparent_option);
    
    pyplot.show();

    return

def standard_deviation_models_CMIP6(data1, data2, data3, data4, data5, data6, 
                      title_plot = "Standard deviation", cmap_plot = "Oranges", clabel_plot = "Quantity [unit of measure]",
                      saving_path = "./figures/standard_deviation_ensemble_CMIP6.png", transparent_option = False):
    
    last_decade_data_mean1 = data1.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean2 = data2.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean3 = data3.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean4 = data4.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean5 = data5.sel(time = slice("2004", "2014")).mean(dim = "time")
    last_decade_data_mean6 = data6.sel(time = slice("2004", "2014")).mean(dim = "time")

    first_decade_data_mean1 = data1.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean2 = data2.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean3 = data3.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean4 = data4.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean5 = data5.sel(time = slice("1979", "1989")).mean(dim = "time")
    first_decade_data_mean6 = data6.sel(time = slice("1979", "1989")).mean(dim = "time")

    difference1 = last_decade_data_mean1 - first_decade_data_mean1
    difference2 = last_decade_data_mean2 - first_decade_data_mean2
    difference3 = last_decade_data_mean3 - first_decade_data_mean3
    difference4 = last_decade_data_mean4 - first_decade_data_mean4
    difference5 = last_decade_data_mean5 - first_decade_data_mean5
    difference6 = last_decade_data_mean6 - first_decade_data_mean6
    
    mean_difference = (difference1 + difference2 +
                       difference3 + difference4 +
                       difference5 + difference6) / 6.0

    divergence_from_mean_difference1 = difference1 - mean_difference
    divergence_from_mean_difference2 = difference2 - mean_difference
    divergence_from_mean_difference3 = difference3 - mean_difference
    divergence_from_mean_difference4 = difference4 - mean_difference
    divergence_from_mean_difference5 = difference5 - mean_difference
    divergence_from_mean_difference6 = difference6 - mean_difference
    
    sum_of_differences_squared = ((divergence_from_mean_difference1)**2 + (divergence_from_mean_difference2)**2 + 
                                  (divergence_from_mean_difference3)**2 + (divergence_from_mean_difference4)**2 + 
                                  (divergence_from_mean_difference5)**2 + (divergence_from_mean_difference6)**2)
    
    standard_deviation = numpy.sqrt((sum_of_differences_squared)/5.0) 
    # We divide by 5 because our sample is composed of less than 30 elements
    
    with matplotlib.rc_context({"font.family" : "serif"}):
        plotmap(standard_deviation, title = title_plot, national = True, 
                proj = "mercator", cmap = cmap_plot, clabel = clabel_plot, grid = None)
        
    pyplot.savefig(saving_path, dpi = 240, transparent = transparent_option);
    
    pyplot.show();

    return


library(tidyverse)
library(glue)

# VOID 

# calcualtes the functional group volume for each refcode
void_process_csv_files <- function(directory_path, before_file_name, after_file_name) {
  before_data = read.csv(glue('{directory_path}/{before_file_name}.csv'))
  after_data = read.csv(glue('{directory_path}/{after_file_name}.csv'))
  
  void_data <- before_data %>%
    rename(Before_Packing_Coefficient = Packing.Coefficient,
           Before_Void_Percent = Void.Percent,
           Probe_Radius = Probe.Size,
           Before_Molecular_Volume = Molecular.Volume,
           Unit_Cell_Volume = Total.Cell.Volume,
           z_Value = z.value) %>% 
    mutate(After_Packing_Coefficient = after_data$Packing.Coefficient,
           After_Void_Percent = after_data$Void.Percent,
           After_Molecular_Volume = after_data$Molecular.Volume,
           Functional_Group_Volume = Before_Molecular_Volume - After_Molecular_Volume,
           Before_Void_Volume = (Unit_Cell_Volume * (Before_Void_Percent/100)),
           After_Void_Volume = (Unit_Cell_Volume * (After_Void_Percent/100))) %>% 
    relocate(z_Value, .after = 'ID') %>% 
    relocate(Unit_Cell_Volume, .after = 'z_Value') %>% 
    relocate(Probe_Radius, .after = 'z_Value') %>% 
    relocate(Before_Void_Volume, .after = 'Before_Void_Percent') %>% 
    relocate(After_Void_Volume, .after = 'After_Void_Percent') %>%
    select(ID,
        Before_Packing_Coefficient,
        Before_Void_Percent,
        Probe_Radius,
        Before_Molecular_Volume,
        Unit_Cell_Volume,
        z_Value,
        After_Packing_Coefficient,
        After_Void_Percent,
        After_Molecular_Volume,
        Functional_Group_Volume,
        Before_Void_Volume,
        After_Void_Volume)

  return(void_data)
}

# creates a dataframe of all the max functional group volumes for processed data
# and the corresponding ID
void_make_data <- function(processed_data) {
  void_data <- processed_data %>% 
    group_by(ID) %>% 
    mutate(Volume = max(Functional_Group_Volume)) %>% 
    filter(Functional_Group_Volume == Volume) %>% 
    distinct(ID, .keep_all = TRUE) %>% 
    select(ID, Probe_Radius, Volume) %>%
    ungroup()

  return(void_data)
}

# removes any outliers from the data
void_remove_outliers <- function(void_data) {
  void_data <- void_data %>%
  filter(Volume >= as.numeric(quantile(Volume, 0.25)) - 1.5 * IQR(Volume)) %>% 
  filter(Volume <= as.numeric(quantile(Volume, 0.75)) + 1.5 * IQR(Volume))
  
  return(void_data)
}

# formats the outliers to save as a txt
void_print_outliers <- function(data) {
  outlier_values <- boxplot.stats(data$Volume)$out
  outliers <- data[data$Volume %in% outlier_values, ]
  
  if (nrow(outliers) == 0) {
    return("no outliers")
  } else {
    return(paste0(outliers$ID, ": ", outliers$Probe_Radius, " | ", outliers$Volume))
  }
}

# GRID

# calculates the functional group volume for each refcode
grid_process_csv_files <- function(directory_path, before_file_name, after_file_name, no_outliers) {
  before_data = read.csv(glue('{directory_path}/{before_file_name}.csv'))
  after_data = read.csv(glue('{directory_path}/{after_file_name}.csv'))
  
  grid_data <- before_data %>% 
    rename(Before_Volume = Sampling.Volume) %>% 
    mutate(After_Volume = after_data$Sampling.Volume,
           Volume = Before_Volume - After_Volume)
    
  return(grid_data)
}

# creates a dataframe for only the functional group volume and refcode
grid_make_data <- function(processed_data) {
  grid_data <- processed_data %>% 
    select(ID, Volume)
  
  return(grid_data)
}

# removes any outliers from the data
grid_remove_outliers <- function(grid_data) {
  grid_data <- grid_data %>%
  filter(Volume >= quantile(Volume, 0.25) - 1.5 * IQR(Volume)) %>%
  filter(Volume <= quantile(Volume, 0.75) + 1.5 * IQR(Volume))
  
  return(grid_data)
}

# formats the outliers to be saved as a txt
grid_print_outliers <- function(data) {
  outlier_values <- boxplot.stats(data$Volume)$out
  outliers <- data[data$Volume %in% outlier_values, ]
  
  if (nrow(outliers) == 0) {
    return("no outliers")
  } else {
    return(paste0(outliers$ID, ": ", outliers$Probe_Radius, " | ", outliers$Volume))
  }
}


# UTIL

# function saves the dataframe as a csv file
save_data <- function(data, directory, output_file_name) {
  write.csv(data, glue('{directory}/{output_file_name}.csv'), row.names = FALSE)
}

make_graphs_folder <- function(directory) {
  if (file.exists(glue('{directory}/Graphs'))) {
    # don't do anything if it already exists and don't throw an error
  }
  else {
    dir.create(file.path(directory, 'Graphs'))
  }
}

source('functions.R')

directory <- glue('D:/Summer_Research/CSD_files_Schepens')
data_types <- c('H', 'F', 'CH3', 'Cl', 'Br', 'I', 'OH', 'NH2', 'NO2', 'CF3', 'OMe', 'Et', 'iPr', 'tBut', 'Ph')
bond_types <- c('sp3', 'vinylic', 'ph', 'sp', 'allylic')
quantity <- '200'
radius_types <- c('Ilia', 'Alv', 'Rmax')

# Initialize a vector to store all output lines
all_outlier_lines <- c()

# Loop through data types
for (data_type in data_types) {
  for (bond_type in bond_types) {
    
    tryCatch({
      file_name <- glue('Void_{data_type}_{bond_type}_Volumes')
      void_data <- read.csv(glue('{directory}/{data_type}/{bond_type}/{file_name}.csv'))
      
      all_outlier_lines <- c(all_outlier_lines, paste0("== ", file_name, " =="))
      all_outlier_lines <- c(all_outlier_lines, get_outlier_n(void_data))
      all_outlier_lines <- c(all_outlier_lines, void_print_outliers(void_data))
    }, warning = function(w) {}, error = function(e) {})
    
    for (radius_type in radius_types) {
      
      tryCatch({
        file_name <- glue('Grid_{data_type}_{bond_type}_{radius_type}_Volumes')
        grid_data <- read.csv(glue('{directory}/{data_type}/{bond_type}/{file_name}.csv'))
        
        all_outlier_lines <- c(all_outlier_lines, paste0("== ", file_name, " =="))
        all_outlier_lines <- c(all_outlier_lines, get_outlier_n(grid_data))
        all_outlier_lines <- c(all_outlier_lines, grid_print_outliers(grid_data))
      }, warning = function(w) {}, error = function(e) {})
      
    }
  }
}

# Write all lines to a text file
writeLines(all_outlier_lines, "list_of_outliers_removed.txt")
source('functions.R')

create_data <- function() {
  data_types <- c('H', 'F', 'CH3', 'Cl', 'Br', 'I', 'OH', 'NH2', 'NO2', 'CF3', 'OMe', 'Et', 'iPr', 'tBut', 'Ph')
  bond_types <- c('sp3', 'vinylic', 'ph', 'sp', 'allylic')
  quantity <- '200'
  radius_types <- c('Alv', 'Ilia', 'Rmax')

  for (data_type in data_types) {
    print(data_type)

    for (bond_type in bond_types) {
      directory <- glue('D:/Summer_Research/CSD_files_Schepens/{data_type}/{bond_type}')
      make_graphs_folder(directory)
      print(bond_type)

      tryCatch({
        # VOID FUNCTIONS
        # DATA PROCESSING
        void_file_name <- glue('Processed_Void_{quantity}_{data_type}_{bond_type}')
        void_output_name <- glue('Void_{data_type}_{bond_type}')

        void_processed_data <- void_process_csv_files(directory, glue('{void_file_name}_Before_Data'), glue('{void_file_name}_After_Data'))
        void_data <- void_make_data(void_processed_data)

        void_no_outliers_data <- void_remove_outliers(void_data)

        save_data(void_processed_data, directory, glue('{void_output_name}_Analyzed_Data'))
        save_data(void_data, directory, glue('{void_output_name}_Volumes'))
        save_data(void_no_outliers_data, directory, glue('{void_output_name}_No_Outliers_Volumes'))

      }, warning = function(w) {}, error = function(e) {})

      for (radius_type in radius_types) {
        tryCatch({
          # GRID FUNCTIONS
          # DATA PROCESSING
          grid_file_name <- glue('Processed_Grid_{quantity}_{data_type}_{bond_type}_{radius_type}')
          grid_output_name <- glue('Grid_{data_type}_{bond_type}_{radius_type}')

          grid_processed_data <- grid_process_csv_files(directory, glue('{grid_file_name}_Before_Data'), glue('{grid_file_name}_After_Data'))
          grid_data <- grid_make_data(grid_processed_data)

          grid_no_outliers_data <- grid_remove_outliers(grid_data)

          save_data(grid_processed_data, directory, glue('{grid_output_name}_Analyzed_Data'))
          save_data(grid_data, directory, glue('{grid_output_name}_Volumes'))
          save_data(grid_no_outliers_data, directory, glue('{grid_output_name}_No_Outliers_Volumes'))

        }, warning = function(w) {}, error = function(e) {})
      }
    }
  }
}

###########################################################################################################################3333

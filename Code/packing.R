library(tidyverse)
library(glue)

# loop this for all other groups
quantity <- 200
data_type <- "Br"
bond_type <- "ph"
radius_type <- "Alv"

directory <- glue('D:/Summer_Research/CSD_files_Schepens/{data_type}/{bond_type}')

pack_file_name <- glue('Processed_Void_{quantity}_{data_type}_{bond_type}')
before_pack_data = read.csv(glue('{directory}/{pack_file_name}_Before_Data.csv'))
after_pack_data = read.csv(glue('{directory}/{pack_file_name}_After_Data.csv'))

pack_data <- before_pack_data %>%
  rename(Before_Packing_Coefficient = Packing.Coefficient,
          Unit_Cell_Volume = Total.Cell.Volume,
          z_Value = z.value) %>% 
  mutate(After_Packing_Coefficient = after_pack_data$Packing.Coefficient,
          Before_Pack_Volume = ((Unit_Cell_Volume * Before_Packing_Coefficient)/z_Value),
          After_Pack_Volume = ((Unit_Cell_Volume * After_Packing_Coefficient)/z_Value),
          Pack_Volume = Before_Pack_Volume - After_Pack_Volume) %>% 
  distinct(ID, .keep_all = TRUE) %>%
  relocate(z_Value, .after = 'ID') %>% 
  relocate(Unit_Cell_Volume, .after = 'z_Value') %>%
  select(ID, z_Value, Unit_Cell_Volume, Before_Packing_Coefficient, After_Packing_Coefficient, Before_Pack_Volume, After_Pack_Volume, Pack_Volume)

grid_file_name <- glue('Processed_Grid_{quantity}_{data_type}_{bond_type}_{radius_type}')
before_grid_data = read.csv(glue('{directory}/{grid_file_name}_Before_Data.csv'))
after_grid_data = read.csv(glue('{directory}/{grid_file_name}_After_Data.csv'))

grid_data <- before_grid_data %>% 
rename(Before_Volume = Sampling.Volume) %>% 
mutate(After_Volume = after_grid_data$Sampling.Volume,
        Volume = Before_Volume - After_Volume)

vols <- pack_data %>%
  mutate(Grid_Volume = grid_data$Volume) %>%
  select(ID, Pack_Volume, Grid_Volume)

output_file_name <- glue('{data_type}_{bond_type}_Pack_Volume_and_Grid_{radius_type}_Volume')
write.csv(vols, glue('{directory}/{output_file_name}.csv'), row.names = FALSE)

vols <- vols %>%
  pivot_longer(names_to = 'Type', values_to = 'Volumes', cols = c(Pack_Volume, Grid_Volume))

vols %>%
  ggplot(aes(x = Type, y = Volumes)) +
  geom_boxplot() + 
  theme_classic() +
  xlab('') +
  ylab(expression('Functional Group Volume (Å'^'3'*')')) + scale_x_discrete(labels = c("Grid Method", "Packing Coefficient")) +
  ggtitle(glue('Grid Method and Packing Coefficient for Br-ph')) + 
  theme(plot.title = element_text(size = 20, hjust = 0.5), axis.title = element_text(size = 20), axis.text = element_text(size = 20))

ggsave(glue('{directory}/Graphs/grid_vs_packing.png'), dpi = 300, units = 'in', width = 8, height = 5)

ggsave(glue('{directory}/Graphs/Fig16.eps'), units = 'in', width = 8, height = 5, device = cairo_ps)

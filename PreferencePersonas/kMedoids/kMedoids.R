install.packages("poLCA")
install.packages("corrplot")
install.packages('igraph')
install.packages("this.path")

library(corrplot)
library(poLCA)
library(cluster)
library(igraph)
library(this.path)


###################################
# PARAMS
###################################

# First, we search for dimensions (meta data items) to combine, to reduce the total dimensionality of the data set.
# For this we compute a correlation between each meta data item and consider those meta data items as similar, with a
# correlation higher than `corr_thres`
corr_thres = .3

# How to handle "I don't know"
# Set this to 'separated' for separate categories and
# set this to 'merged' 1 for merged categories
# There is no sanity-check implemented. If you use any other number than 0 or 1, the script might go crazy.
idk = 'merged'






###################################
# SCRIPT
###################################

# Instead of hardcoded paths, we use this:
dir <- dirname(this.path())

# Read data
df <- read.csv(file.path(dir, "..", "PreferencePersonasInput.csv"), header = TRUE)
df <- df[ , setdiff(names(df), c("CASE", 'Persona'))]
df[] <- lapply(df, as.integer)

# Handle I don't know
df[is.na(df)] <- if (idk == 'separated') 0 else 1



# Compute correlation matrix for columns (i.e., questionnaire items) to identify similar items.
cor_mat <- cor(df, method = "spearman", use = "pairwise.complete.obs")

write.csv(
    cor_mat,
    file.path(
        dir,
        paste("kMedoids_Correlation_Matrix.csv", sep="")
    )
)

# Consider items with correlation \rho > .5 as similar
high_pairs <- which(cor_mat > corr_thres  & cor_mat < 1, arr.ind = TRUE)

high_pairs_df <- data.frame(
  item1 = rownames(cor_mat)[high_pairs[, 1]],
  item2 = colnames(cor_mat)[high_pairs[, 2]],
  rho = cor_mat[high_pairs]
)

high_pairs_df <- high_pairs_df[
  as.character(high_pairs_df$item1) < as.character(high_pairs_df$item2),
]



# Build a graph to identify groups from the thresholded correlation
g <- graph_from_data_frame(high_pairs_df[, c("item1", "item2")], directed = FALSE)
comp <- components(g)

groups_list <- split(names(comp$membership), comp$membership)
groups_list <- groups_list[sapply(groups_list, length) >= 2]


if (length(groups_list) > 0) {
  for (i in seq_along(groups_list)) {
    vars <- groups_list[[i]]
    df[[paste0("scale_", i)]] <- rowMeans(df[, vars], na.rm = TRUE)
    df <- df[ , setdiff(names(df), vars)]
  }
}




# Run kMedoids Clustering with gower distance and 2-6 clusters. Compute Silhouette-score.
d <- daisy(df, metric = "gower")

results <- data.frame()
pam_models <- list()
pred_list <- list()

for (k in 2:5) {
  pam_fit <- pam(d, k = k, diss = TRUE)
  pam_models[[paste0("k_", k)]] <- pam_fit

  pred_list[[paste0("PAM_k_", k)]] <- pam_fit$clustering

  results <- rbind(
    results,
    data.frame(
      k = k,
      avg_silhouette = pam_fit$silinfo$avg.width
    )
  )
}



# Export everything

write.csv(
    pred_list,
    file.path(
        dir,
        paste("kMedoids_", idk, "Categories_t", corr_thres, ".csv", sep="")
    ),
    row.names = FALSE
)
write.csv(
    df,
    file.path(
        dir,
        paste("kMedoids_Data_", idk, "Categories_t", corr_thres, ".csv", sep="")
    ),
    row.names = FALSE
)

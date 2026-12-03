install.packages("MASS")
install.packages("brant")
install.packages("emmeans")
install.packages("dplyr")
install.packages("tidyr")
install.packages("this.path")

library(MASS)
library(brant)
library(emmeans)
library(dplyr)
library(tidyr)
library(this.path)

# Instead of hardcoded paths, we use this:
dir <- dirname(this.path())

# Open sink to write Console Output to .txt
file.path(dir, "OLR_Console.txt")
sink(file.path(dir, "OLR_Console.txt"), append = FALSE, split = TRUE)

# Read the Input DataFrame
df <- read.csv(file.path(dir, "OLR_Input.csv"), header = TRUE)

# Get all meta-data-columns
target_cols <- setdiff(colnames(df), c("Persona", "CASE"))

# Transform from wide to long
df_long <- df %>%
  pivot_longer(
    cols = -c(CASE, Persona),
    names_to = "metadata",
    values_to = "rating"
  ) %>%
  filter(!is.na(rating)) %>%
  mutate(
    Persona = factor(Persona, levels = c("Cynic", "Guardian", "Pragmatist")),
    metadata = factor(metadata),
    rating = ordered(rating, levels = c(1, 2, 3, 4))
  )

results_df <- data.frame()

for (col in target_cols) {
    cat("\n\n\n\n\n\n----------------------------\n")
    cat("Processing:", col, "\n")

    # Contingency Table
    cont_table <- table(df$Persona, df[[col]])
    print(cont_table)

    # Select column in dataframe
    dat <- df_long %>% filter(metadata == col)

    # 1. Ref is Guardian
    dat$Persona <- relevel(dat$Persona, ref = "Guardian")

    # Compute Model
    olr1 <- polr(rating ~ Persona, data = dat, Hess = TRUE)
    coefs1 <- coef(summary(olr1))
    print(summary(olr1))

    # Build result df
    res1 <- data.frame(
        estimate = coefs1[, "Value"],
        se = coefs1[, "Std. Error"],
        t = coefs1[, "t value"],
        p = 2 * pnorm(abs(coefs1[, "t value"]), lower.tail = FALSE),
        OR = exp(coefs1[, "Value"]),
        OR_CI_low = exp(coefs1[, "Value"] - 1.96 * coefs1[, "Std. Error"]),
        OR_CI_up = exp(coefs1[, "Value"] + 1.96 * coefs1[, "Std. Error"])
    )

    print(res1)

    # 2. Ref is Pragmatist
    dat$Persona <- relevel(dat$Persona, ref = "Pragmatist")

    # Compute Model
    olr2 <- polr(rating ~ Persona, data = dat, Hess = TRUE)
    coefs2 <- coef(summary(olr2))
    print(summary(olr2))

    # Build result df
    res2 <- data.frame(
      estimate = coefs2[, "Value"],
      se = coefs2[, "Std. Error"],
      t = coefs2[, "t value"],
      p = 2 * pnorm(abs(coefs2[, "t value"]), lower.tail = FALSE),
      OR = exp(coefs2[, "Value"]),
      OR_CI_low = exp(coefs2[, "Value"] - 1.96 * coefs2[, "Std. Error"]),
      OR_CI_up = exp(coefs2[, "Value"] + 1.96 * coefs2[, "Std. Error"])
    )

    print(res2)


    # Run Brant
    bt <- brant(olr1)

    bt_res <- data.frame(
      brant_global = if ("Omnibus" %in% rownames(bt)) bt["Omnibus", "probability"] else NA,
      brant_c = if ("PersonaCynic" %in% rownames(bt)) bt["PersonaCynic", "probability"] else NA,
      brant_p = if ("PersonaPragmatist" %in% rownames(bt)) bt["PersonaPragmatist", "probability"] else NA
    )


    # Print warning, if brant is significant.
    if(bt_res$brant_global <=.05) {
        cat('!! Parallel Regression Assumption does not hold !!\n')
    }



    # Build Dataframe
    rdf <- data.frame(
        metadata = col,

        # Ref Guardian, Compared to Cynic
        cg_coef = res1["PersonaCynic", "estimate"],
        cg_se = res1["PersonaCynic", "se"],
        cg_z = res1["PersonaCynic", "t"],
        cg_p = res1["PersonaCynic", "p"],
        cg_odds_ratio = res1["PersonaCynic", "OR"],
        cg_or_ci_low = res1["PersonaCynic", "OR_CI_low"],
        cg_or_ci_up = res1["PersonaCynic", "OR_CI_up"],

        # Ref Guardian, Compared to Pragmatist
        pg_coef = res1["PersonaPragmatist", "estimate"],
        pg_se = res1["PersonaPragmatist", "se"],
        pg_z = res1["PersonaPragmatist", "t"],
        pg_p = res1["PersonaPragmatist", "p"],
        pg_odds_ratio = res1["PersonaPragmatist", "OR"],
        pg_or_ci_low = res1["PersonaPragmatist", "OR_CI_low"],
        pg_or_ci_up = res1["PersonaPragmatist", "OR_CI_up"],

        # Ref Pragmatist, Compared to Guardian, Redundant to above
        gp_coef = res2["PersonaGuardian", "estimate"],
        gp_se = res2["PersonaGuardian", "se"],
        gp_z = res2["PersonaGuardian", "t"],
        gp_p = res2["PersonaGuardian", "p"],
        gp_odds_ratio = res2["PersonaGuardian", "OR"],
        gp_or_ci_low = res2["PersonaGuardian", "OR_CI_low"],
        gp_or_ci_up = res2["PersonaGuardian", "OR_CI_up"],

        # Ref Pragmatist, Compared to Cynic
        cp_coef = res2["PersonaCynic", "estimate"],
        cp_se = res2["PersonaCynic", "se"],
        cp_z = res2["PersonaCynic", "t"],
        cp_p = res2["PersonaCynic", "p"],
        cp_odds_ratio = res2["PersonaCynic", "OR"],
        cp_or_ci_low = res2["PersonaCynic", "OR_CI_low"],
        cp_or_ci_up = res2["PersonaCynic", "OR_CI_up"],

        # Brant Test
        brant_global = bt_res$brant_global,
        brant_c = bt_res$brant_c,
        brant_p = bt_res$brant_p,

        # Contingency Table
        c1 = if ("Cynic" %in% rownames(cont_table) && "1" %in% colnames(cont_table)) cont_table["Cynic", "1"] else NA,
        c2 = if ("Cynic" %in% rownames(cont_table) && "2" %in% colnames(cont_table)) cont_table["Cynic", "2"] else NA,
        c3 = if ("Cynic" %in% rownames(cont_table) && "3" %in% colnames(cont_table)) cont_table["Cynic", "3"] else NA,
        c4 = if ("Cynic" %in% rownames(cont_table) && "4" %in% colnames(cont_table)) cont_table["Cynic", "4"] else NA,
        g1 = if ("Guardian" %in% rownames(cont_table) && "1" %in% colnames(cont_table)) cont_table["Guardian", "1"] else NA,
        g2 = if ("Guardian" %in% rownames(cont_table) && "2" %in% colnames(cont_table)) cont_table["Guardian", "2"] else NA,
        g3 = if ("Guardian" %in% rownames(cont_table) && "3" %in% colnames(cont_table)) cont_table["Guardian", "3"] else NA,
        g4 = if ("Guardian" %in% rownames(cont_table) && "4" %in% colnames(cont_table)) cont_table["Guardian", "4"] else NA,
        p1 = if ("Pragmatist" %in% rownames(cont_table) && "1" %in% colnames(cont_table)) cont_table["Pragmatist", "1"] else NA,
        p2 = if ("Pragmatist" %in% rownames(cont_table) && "2" %in% colnames(cont_table)) cont_table["Pragmatist", "2"] else NA,
        p3 = if ("Pragmatist" %in% rownames(cont_table) && "3" %in% colnames(cont_table)) cont_table["Pragmatist", "3"] else NA,
        p4 = if ("Pragmatist" %in% rownames(cont_table) && "4" %in% colnames(cont_table)) cont_table["Pragmatist", "4"] else NA
    )

   results_df <- rbind(results_df, rdf)
}

# Export
names(results_df) <- gsub(x = names(results_df), pattern = "\\.", replacement = " ")
write.csv(results_df, file.path(dir, "OLR_Results.csv"), row.names = FALSE)

# Close the sink
sink()

from typing import List

import pandas as pd
import numpy as np

from .Configuration import PC_COLUMNS, PPB_COLUMNS, INVERSE_ITEMS, METADATA_MAPPING


class Datasource:

    def __init__(self):
        """
        Loads the data set from the study, stores it in `raw_data`.
        Filtered data is stored in `filtered_data`.

        Filters the data for invalid samples.We consider a sample invalid:
            - If the participant did not finish the questionnaire (`FINISHED != 1`)
            - No consent was given (`BE02 != 1`)
            - If the participant did not use a computer to answer the questionnaire (`AB06 != 1`)
            - If there was an error in the assignment task
            - Low concentration reported (`AB04 == 3`)
            - If someone did not answer any question in either "Privacy Protection Behavior" or "Privacy Concern"

        As the answers for reversed items are already reversed in the dataset, we do not have to reverse them here.

        """
        self.raw_data = pd.read_csv('./data/Survey Data.csv', encoding="utf-16", sep='\t')

        #
        #
        #
        # Filtering
        print(f'Initial:                     {len(self.raw_data)}')

        # Did not finish
        print(f'Did not finish:            - {str(len(self.raw_data.query("FINISHED != 1"))).rjust(3)}')
        data = self.raw_data.query('FINISHED == 1')

        # No consent given (should not appear)
        print(f'No consent given:          - {str(len(data.query("BE02 != 1"))).rjust(3)}')
        data = data.query('BE02 == 1')

        # Did not use a computer
        print(f'No Computer Used:          - {str(len(data.query("AB06 != 1"))).rjust(3)}')
        data = data.query('AB06 == 1')

        # Error in task assessment
        filter_col = [col for col in data if col.startswith('ME01')]
        mask = data[filter_col].sum(axis=1) == 399

        print(f'Error in Assignment Task:  - {str((~mask).sum()).rjust(3)}')

        data = data[mask]

        # Low concentration reported
        print(f'Low concentration:         - {str(len(data.query("AB04 == 3"))).rjust(3)}')
        self.filtered_data = data.query('AB04 != 3').copy()

        # Did not answer any question in either "Privacy Protection Behavior" or "Privacy Concern"
        mask = (self.compute_persona_means() == -1).any(axis=1)
        print(f'Missing Answers:           - {str(mask.sum()).rjust(3)}')
        self.filtered_data = self.filtered_data[~mask]

        # Total
        print('-------------------------------------')
        print(f'Total:                       {str(len(self.filtered_data)).rjust(3)}\n\n')


    def compute_persona_means(self):
        """
        Computes the mean for the dimensions
            - Privacy Protection Behavior
            - Privacy Concern
        and returns them as a `pd.DataFrame`.

        :return: Returns the mean for Privacy Protection Behavior and Privacy Concern.
            DataFrame is of shape (n, 2)
            Example:
                         Mean_Behavior  Mean_Concern
                    0             3.00      2.000000
                    1             2.75      3.000000
                    2             3.00      3.000000
        """

        def mean(columns: List[str]):
            """
            Compute the cleared mean for the given list of columns.

            Cleared mean is defined as:
                - "Don't know"s are ignored during mean-computation
                - If there are only "Don't know"s, the mean is -1.

            :param columns: List of columns to compute the mean for.
            :return: Returns a ``pd.Series`` of size (n, 1)
                Example:
                    0      3.00
                    1      2.75
                    2      3.00

            """
            # Get the columns, containing only the answers of interest
            answers = self.filtered_data[columns].copy()

            # Set "Don't know"s to nan, as they will be ignored during mean computation below.
            answers[answers == -1] = np.nan

            # Compute means
            means = answers.mean(skipna=True, axis=1)

            # If there is someone who did not answer any item, set it to -1 (which correspond to "Dont't know").
            means[means.isna()] = -1

            return means

        # Compute the means for both dimensions
        return pd.DataFrame({
            'CASE': self.filtered_data['CASE'],
            'Mean_Behavior': mean(PPB_COLUMNS),
            'Mean_Concern': mean(PC_COLUMNS)
        })


    def reverse_items(self):
        """
        While the items, which should be inverse, are already in inverse in the data set, we sometimes need to
        re-inverse them (for example for comparing them directly to the Schomakers et al. data set).

        This function inverses the necessary items and returns them as a fresh data frame.

        :return: Dataframe with inversed items.
        """
        df = self.filtered_data.copy()
        # Reversing items
        df[INVERSE_ITEMS] = 6 - df[INVERSE_ITEMS].copy()

        # Reset "Don't Know"s to -1
        df[df[INVERSE_ITEMS] == 7] = -1

        return df


    def get_metadata_ratings(self):
        """
        Returns the metadata ratings per meta datum on a scale from 1-4.
        1 is "Unimportant" and 4 is "Important".

        Don't understand is -1.

        :return: pd.Dataframe. (n, m), n = # Participants, m = # Metadata
        """
        answers = self.filtered_data[['CASE']].copy()
        mask = [1, 2, 3, 4, -1]

        for col_name in METADATA_MAPPING.keys():
            df = pd.DataFrame(self.filtered_data.filter(regex=rf"^{col_name}_\d$") == 2)
            mapping = dict(zip(df.columns, mask))

            answers[METADATA_MAPPING[col_name]] = df.idxmax(axis=1).map(mapping)

        return answers


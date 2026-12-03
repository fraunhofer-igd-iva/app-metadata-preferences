# Artifact Appendix

Paper title: 
**Matching Privacy Personas with App Metadata: Towards Personalized, Privacy-Aware Relevance for Mobile App Retrieval**

Requested Badge(s):
- [x] **Available**
- [ ] **Functional**
- [ ] **Reproduced**


## Description
This is the supplemental material to our PETS paper **"Matching Privacy Personas with App Metadata: Towards Personalized,
Privacy-Aware Relevance for Mobile App Retrieval"** by 
[Jonas Stromberg](https://orcid.org/0000-0002-8683-4641), 
[Ruth Hartmann](https://orcid.org/0009-0006-7894-891X) and 
[Jörn Kohlhammer](https://orcid.org/0000-0003-1706-8979) (PoPETS, 2027).

It contains the code for replicating (most of) our statistical analysis and additional information on the user study.
Due to our anonymization, we do not provide any demographic data, and hence, no demographic analyses in this repository.


### Security/Privacy Issues and Ethical Concerns

During the design, conduction, and evaluation of our user study, we followed the principles and guidelines published 
by the ethics board of [TU Darmstadt](https://www.intern.tu-darmstadt.de/gremien/ethikkommisson/index.en.jsp).  
These guidelines sustain the principles set out in the [Menlo Report](https://www.doi.org/10.1109/MSP.2012.52.
We also drew upon previous studies that had received approval from the commission and were very similar in design.
In particular, we carefully evaluated the following factors:


#### Informed Consent
We targeted our study at persons aged 18 or older who had sufficient understanding and awareness to provide informed consent.
At the beginning of the study, we informed participants about the goal and conditions of the experiment.
In particular, we did not mask or conceal the goal of the study, but made it as transparent as possible.
We ensured that the study did not pose any risks to individuals beyond those they might encounter in everyday life.


#### Protection of Personal Data
We explained in detail the participants' rights regarding their personal data in accordance with applicable laws, such as the [General Data Protection Regulation (GDPR) of the European Union (EU)]( http://data.europa.eu/eli/reg/2016/679/2016-05-0).
These rights include the right to access, correct, and delete the collected data without giving a reason and without any disadvantage to the individual.
As we conducted the study in the EU, we ensured that the data were stored and processed exclusively on servers in Germany.
We provided the privacy policy in a PDF file for download and for the participants' records.
We further ensured that the insights obtained from the study are published in a way that prevents the deanonymization of any participant by deliberately reporting only aggregated demographic data in this paper.
We did not use the collected demographic information to reveal the identity of any individual during the analysis.
Finally, we refrained from providing demographic data as part of the supplemental material to protect our participants.


#### Voluntariness \& Compensation
Participation was voluntary, and participants could withdraw from the study at any time by closing their browser.
In this case, no further data were collected, and any data already collected were deleted.
Student participants received half a participant hour, which is required for graduation.
This compensation was well above the average time student participants needed to complete the study ($\Delta t = 15.4$ minutes).
All participants who completed the questionnaire and requested this compensation received it without exception.
No other compensation was provided.


#### Fairness and Equity
We treated all participants equally.
However, we had to exclude some participants from the analysis.
We did so based on predefined criteria.
These criteria are reported in the paper and were as follows:
(1) participants who used a smartphone to complete the questionnaire,
(2) technical difficulties in the rating task, where some metadata items were accidentally assigned to more than one category,
and (3) participants who self-reported low concentration throughout the questionnaire.
However, even if participants were excluded, they still received compensation if they requested it.


#### Transparency
Our goal was and remains to communicate the details of the study to our participants, as well as in this paper, as transparently as possible.
Hence, we briefly explained the goal of the study at the beginning and provided a full explanation to the participants during the debriefing.

#### Availability
The Informed Consent formular as well as an example study run is available here: ``./StudyRecordings/``


## Environment

To run our scripts, you will need to set up a virtual environment for python and install the required packages listed in 
`./requirements.txt`. Details on how to set up the project are described in ``./ReadMe.md``


### Accessibility

The repository is available here: https://github.com/fraunhofer-igd-iva/app-metadata-preferences.

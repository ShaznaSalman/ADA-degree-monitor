/**
 * CreateGoogleForm.gs
 * -------------------------------------------------------------------------
 * Google Apps Script that builds the "Commuting Challenges in Sri Lanka"
 * survey (DA1006 Group Project) as a Google Form automatically.
 *
 * HOW TO USE
 *   1. Go to https://script.google.com  ->  New project
 *   2. Delete any sample code, paste this whole file in.
 *   3. Click Save, then Run -> createCommutingSurveyForm
 *   4. Approve the permission prompt the first time (it needs to create Forms).
 *   5. Open the Execution log: it prints the live form URL and the edit URL.
 *
 * Notes
 *   - Questions 10-15 and 17-21 are 1-5 agreement scales
 *     (1 = Strongly Disagree ... 5 = Strongly Agree).
 *   - Q1 (consent) sends "No" straight to Submit, ending the survey.
 *   - "Other (please specify)" options use Google Forms' built-in Other box.
 * -------------------------------------------------------------------------
 */

function createCommutingSurveyForm() {
  // ----- Create the form -------------------------------------------------
  var form = FormApp.create('Understanding Commuting Challenges and Their Impact on Quality of Life');

  form.setTitle('Understanding Commuting Challenges and Their Impact on Quality of Life')
      .setDescription(
        'Dear Respondent,\n\n' +
        'We are conducting a research study as part of a course’s Group Project at the ' +
        'Department of Statistics in the University of Colombo. In this study we aim to ' +
        'understand the commuting challenges faced by working professionals and students in ' +
        'Sri Lanka and how these challenges impact their daily lives.\n\n' +
        'This survey seeks to identify the primary commuting challenges, assess their impact ' +
        'on productivity, health, and quality of life, and explore potential solutions from ' +
        'your perspective as someone who commutes regularly.\n\n' +
        'Your participation is entirely voluntary. You may skip any question you are ' +
        'uncomfortable answering and may withdraw from the survey at any time without any ' +
        'penalties or consequences.\n\n' +
        'This survey takes approximately 5-7 minutes to complete.\n\n' +
        'Your responses are completely anonymous and confidential. We do not collect any ' +
        'personally identifiable information (name, phone number, email address, or ID number). ' +
        'Your responses will be used only for academic research purposes and will never be ' +
        'shared with third parties.\n\n' +
        'To participate, you must be: 18 years of age or older; currently employed or enrolled ' +
        'as a student; commuting regularly (at least 3 days per week); and commuting within ' +
        'Sri Lanka.\n\n' +
        'By proceeding to answer the questions below, you confirm that you have read and ' +
        'understood the purpose of this study, that participation is entirely voluntary, that ' +
        'you meet the inclusion criteria, and that you consent to participate in this research study.')
      .setProgressBar(true)
      .setCollectEmail(false);

  // =======================================================================
  // SECTION 1: INFORMED CONSENT & INTRODUCTION
  // =======================================================================
  var consent = form.addMultipleChoiceItem();
  consent.setTitle('Do you consent to participate in this survey?')
         .setRequired(true);

  // "No" ends the survey; "Yes" continues to the next page.
  consent.setChoices([
    consent.createChoice('Yes, I consent to participate in this survey',
                         FormApp.PageNavigationType.CONTINUE),
    consent.createChoice('No, I do not wish to participate',
                         FormApp.PageNavigationType.SUBMIT)
  ]);
  consent.setHelpText('If "No" is selected, the survey ends here. ' +
                      'Thank you for your consideration.');

  // =======================================================================
  // SECTION 2: DEMOGRAPHICS (Questions 2-6)
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 2: Demographics');

  form.addMultipleChoiceItem()
      .setTitle('What is your age?')
      .setChoiceValues([
        '18-25 years', '26-35 years', '36-45 years',
        '46-55 years', '56 years and above'])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle('What is your gender?')
      .setChoiceValues(['Male', 'Female', 'Other', 'Prefer not to say'])
      .setRequired(true);

  var employment = form.addMultipleChoiceItem();
  employment.setTitle('What is your current employment status?')
            .setChoiceValues([
              'Employed full-time', 'Employed part-time', 'Self-employed',
              'Student (not working)', 'Both working and studying'])
            .showOtherOption(true)   // "Other (please specify)"
            .setRequired(true);

  form.addParagraphTextItem()
      .setTitle('What is your occupation or field of study?')
      .setHelpText('Please describe your current job title or field of study ' +
                   '(e.g., Software Engineer, Business Administration, Nursing, etc.)')
      .setRequired(true);

  var district = form.addMultipleChoiceItem();
  district.setTitle('Which district or city do you primarily commute in?')
          .setChoiceValues([
            'Colombo', 'Kandy', 'Galle', 'Jaffna',
            'Trincomalee', 'Matara', 'Negombo'])
          .showOtherOption(true)
          .setRequired(true);

  // =======================================================================
  // SECTION 3: COMMUTING PATTERNS (Questions 7-9)
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 3: Commuting Patterns');

  form.addMultipleChoiceItem()
      .setTitle('How long is your one-way commute to work/educational institution?')
      .setChoiceValues([
        'Less than 15 minutes', '15-30 minutes', '30-45 minutes',
        '45-60 minutes', '60-90 minutes', 'More than 90 minutes'])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle('How many days per week do you commute?')
      .setChoiceValues([
        '3 days per week', '4 days per week', '5 days per week',
        '6 days per week', '7 days per week'])
      .setRequired(true);

  var mode = form.addMultipleChoiceItem();
  mode.setTitle('What is your primary mode of transportation for commuting?')
      .setHelpText('Please select the transportation mode you use most frequently.')
      .setChoiceValues([
        'Public bus', 'Private car', 'Motorcycle/Scooter', 'Train/Railway',
        'Bicycle', 'Walking', 'Mixed modes (combination of above)'])
      .showOtherOption(true)
      .setRequired(true);

  // =======================================================================
  // SECTION 4: COMMUTING CHALLENGES (Questions 10-15) - 1-5 agreement scale
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 4: Commuting Challenges')
      .setHelpText('Please indicate your level of agreement with each statement:\n' +
                   '1 = Strongly Disagree | 2 = Disagree | 3 = Neutral | ' +
                   '4 = Agree | 5 = Strongly Agree');

  addAgreementScale(form,
    'Traffic congestion is a significant problem during my commute.');
  addAgreementScale(form,
    'I frequently experience delays in reaching my destination due to traffic or transport issues.');
  addAgreementScale(form,
    'The cost of commuting is a financial burden for me.');
  addAgreementScale(form,
    'I have safety concerns during my commute (e.g., accidents, crime, harassment).');
  addAgreementScale(form,
    'The public transportation system is reliable and available when I need it.');
  addAgreementScale(form,
    'Road and transportation infrastructure in my area is adequate.');

  // =======================================================================
  // SECTION 5: ESTIMATED COMMUTING COSTS (Question 16)
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 5: Estimated Commuting Costs');

  form.addMultipleChoiceItem()
      .setTitle('What is your approximate monthly expenditure on commuting?')
      .setChoiceValues([
        'Less than Rs. 1,000',
        'Rs. 1,000 - Rs. 2,500',
        'Rs. 2,500 - Rs. 5,000',
        'Rs. 5,000 - Rs. 7,500',
        'Rs. 7,500 - Rs. 10,000',
        'More than Rs. 10,000'])
      .setRequired(true);

  // =======================================================================
  // SECTION 6: IMPACT ON QUALITY OF LIFE (Questions 17-21) - 1-5 scale
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 6: Impact on Quality of Life')
      .setHelpText('Please indicate your level of agreement with each statement:\n' +
                   '1 = Strongly Disagree | 2 = Disagree | 3 = Neutral | ' +
                   '4 = Agree | 5 = Strongly Agree');

  addAgreementScale(form,
    'Commuting challenges negatively impact my work/academic productivity.');
  addAgreementScale(form,
    'Commuting challenges affect my work-life balance negatively.');
  addAgreementScale(form,
    'Commuting causes me physical health problems (e.g., fatigue, back pain, stress-related issues).');
  addAgreementScale(form,
    'Commuting causes me mental health problems (e.g., stress, anxiety, frustration).');
  addAgreementScale(form,
    'Commuting challenges reduce the time I spend with family and loved ones.');

  // =======================================================================
  // SECTION 7: COPING STRATEGIES (Questions 22-23)
  // =======================================================================
  form.addPageBreakItem()
      .setTitle('Section 7: Coping Strategies');

  var strategies = form.addCheckboxItem();
  strategies.setTitle('Which of the following strategies do you use to manage commuting challenges?')
            .setHelpText('Please select all strategies that apply to you.')
            .setChoiceValues([
              'Flexible work/study hours',
              'Carpooling or ridesharing',
              'Remote work/online classes',
              'Changing my commute route',
              'Using alternative transportation modes',
              'Planning my commute in advance',
              'Listening to music, podcasts, or audiobooks during commute',
              'Working or studying during commute',
              'Taking breaks to manage stress',
              'None of the above'])
            .showOtherOption(true)
            .setRequired(true);

  form.addParagraphTextItem()
      .setTitle('What improvements would you like to see to address commuting challenges?')
      .setHelpText('Please share your suggestions for improving commuting conditions ' +
                   'and reducing commuting challenges in Sri Lanka. This could include ' +
                   'infrastructure improvements, policy changes, employer/educational ' +
                   'institution support, or any other solutions you think would be effective.')
      .setRequired(false);

  // ----- Closing message -------------------------------------------------
  form.setConfirmationMessage(
    'Thank you for completing this survey!\n\n' +
    'Your responses are valuable and will contribute to our understanding of ' +
    'commuting challenges in Sri Lanka, supporting the DA1006 Group Project ' +
    'research initiative.');

  // ----- Output the links ------------------------------------------------
  Logger.log('FORM CREATED SUCCESSFULLY');
  Logger.log('Live (share) URL : ' + form.getPublishedUrl());
  Logger.log('Edit URL         : ' + form.getEditUrl());
}

/**
 * Helper: adds a required 1-5 linear scale question
 * (1 = Strongly Disagree ... 5 = Strongly Agree).
 */
function addAgreementScale(form, statement) {
  form.addScaleItem()
      .setTitle(statement)
      .setBounds(1, 5)
      .setLabels('Strongly Disagree', 'Strongly Agree')
      .setRequired(true);
}

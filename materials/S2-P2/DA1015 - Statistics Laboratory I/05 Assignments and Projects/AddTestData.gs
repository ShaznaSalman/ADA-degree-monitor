/**
 * AddTestData.gs
 * -------------------------------------------------------------------------
 * Submits 3 complete TEST responses to your existing Google Form so you can
 * confirm every question records data correctly.
 *
 * HOW TO USE
 *   1. Paste this into the same Apps Script project (new file is fine).
 *   2. Select function  generateTestResponses  and click Run.
 *   3. Open your form -> Responses tab: you should see 3 responses.
 *
 * To REMOVE the test data afterwards:
 *   - Open the form -> Responses tab -> three-dot menu -> "Delete all responses".
 *   (Programmatic responses cannot be deleted one-by-one via script, so clear
 *    them all before you start collecting real data.)
 * -------------------------------------------------------------------------
 */

var FORM_ID = '1yrLvM2v3A1hyvXDVez6Qwuoz19YeN_CWzea3KbfVTzk';

function generateTestResponses() {
  var form = FormApp.openById(FORM_ID);

  // Sample free-text answers, one per test respondent.
  var occupations   = ['Software Engineer', 'Nursing Student', 'Business Administration'];
  var improvements  = [
    'More frequent and reliable public buses, plus dedicated bus lanes.',
    'Better train schedules and safer pedestrian crossings.',
    'Flexible/hybrid work policies and improved road infrastructure.'];

  for (var t = 0; t < 3; t++) {
    var formResponse = form.createResponse();
    var items = form.getItems();

    for (var i = 0; i < items.length; i++) {
      var item = items[i];
      var type = item.getType();

      if (type === FormApp.ItemType.MULTIPLE_CHOICE) {
        var mc = item.asMultipleChoiceItem();
        var choices = mc.getChoices();
        var title = mc.getTitle().toLowerCase();

        var value;
        if (title.indexOf('consent') !== -1) {
          value = choices[0].getValue();            // always "Yes" -> full survey
        } else {
          value = choices[t % choices.length].getValue();  // vary per respondent
        }
        formResponse.withItemResponse(mc.createResponse(value));

      } else if (type === FormApp.ItemType.SCALE) {
        var scale = item.asScaleItem();
        var val = [3, 4, 2][t];                     // vary the 1-5 rating per respondent
        formResponse.withItemResponse(scale.createResponse(val));

      } else if (type === FormApp.ItemType.CHECKBOX) {
        var cb = item.asCheckboxItem();
        var cbChoices = cb.getChoices();
        var picks = [];
        for (var k = 0; k <= t && k < cbChoices.length; k++) {
          picks.push(cbChoices[k].getValue());      // respondent 1 picks 1, #2 picks 2, #3 picks 3
        }
        formResponse.withItemResponse(cb.createResponse(picks));

      } else if (type === FormApp.ItemType.PARAGRAPH_TEXT) {
        var para = item.asParagraphTextItem();
        var pTitle = para.getTitle().toLowerCase();
        var text = (pTitle.indexOf('occupation') !== -1) ? occupations[t] : improvements[t];
        formResponse.withItemResponse(para.createResponse(text));

      } else if (type === FormApp.ItemType.TEXT) {
        formResponse.withItemResponse(item.asTextItem().createResponse('Test answer ' + (t + 1)));
      }
      // PAGE_BREAK / SECTION_HEADER items have no response - skipped.
    }

    formResponse.submit();
    Logger.log('Submitted test response #' + (t + 1));
  }

  Logger.log('DONE: 3 test responses submitted. Check the Responses tab.');
}

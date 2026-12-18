function onDonationSubmit(e) {
  const [timestamp, item, qty, donor] = e.values;
  MailApp.sendEmail({
    to: "coordinator@example.org",
    subject: `New Pantry Donation: ${qty}x ${item}`,
    body: `${donor} logged ${qty}x ${item} at ${timestamp}. Update pantry.db when sorted.`
  });
}

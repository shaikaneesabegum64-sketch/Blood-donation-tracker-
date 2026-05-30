
Main.dart(About Page):
import 'package:flutter/material.dart';

class AboutPage extends StatelessWidget { const AboutPage({super.key});
@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text("About"), backgroundColor: Colors.red,
),
body: Padding(
padding: const EdgeInsets.all(20.0), child: SingleChildScrollView( child: Column(
crossAxisAlignment: CrossAxisAlignment.start, children: const [
Center(
child: Icon(Icons.bloodtype, color: Colors.red, size: 80),
),
SizedBox(height: 20), Center(
child: Text(
"Smart Blood Donation Tracker",
style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold), textAlign: TextAlign.center,
),
),
SizedBox(height: 10), Text(
"The Smart Blood Donation Tracker is an innovative mobile application designed to simplify and enhance the process of blood donation management. It connects donors, recipients, and blood banks efficiently to ensure timely help during emergencies.",
textAlign: TextAlign.justify, style: TextStyle(fontSize: 16),
),
SizedBox(height: 20), Text(
"🌟 Key Features:",
style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
),
SizedBox(height: 10), Text(
"• Donor registration and profile management\n"
"• Real-time search for donors by city and blood type\n" "• Donation date tracking and reminders\n"

"• Simple and user-friendly design", style: TextStyle(fontSize: 16),
),
SizedBox(height: 20), Text(
"💡 Our Mission:",
style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
),
SizedBox(height: 10), Text(
"To save lives by making blood donation faster, easier, and more accessible for everyone through digital innovation.",
textAlign: TextAlign.justify, style: TextStyle(fontSize: 16),
),
SizedBox(height: 20), Text(
"📞 Contact Us:",
style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
),
SizedBox(height: 10), Text(
"Email: support@bloodtracker.com\nPhone: +91 98765 43210\nWebsite: www.bloodtracker.com",
style: TextStyle(fontSize: 16),
),
SizedBox(height: 40), Center(
child: Text(
"© 2025 Smart Blood Donation Tracker\nAll Rights Reserved.", textAlign: TextAlign.center,
style: TextStyle(color: Colors.grey, fontSize: 14),
),
),
],
),
),
),
);
}
}

Update Page:
import 'package:flutter/material.dart'; import 'package:intl/intl.dart';
class BloodDonationUpdatesPage extends StatelessWidget { const BloodDonationUpdatesPage({super.key});

// Sample donor list
final List<Map<String, dynamic>> donors = const [
{"name": "Shaik Aneesa", "bloodGroup": "B+", "lastDonated": "2025-04-20"},

{"name": "Mohammed Rizwan", "bloodGroup": "O-", "lastDonated": "2025-07-10"},
{"name": "Ayesha Begum", "bloodGroup": "A+", "lastDonated": "2025-03-15"},
];

// Function to check availability based on 6 months rule String checkAvailability(String lastDate) {
final lastDonationDate = DateTime.parse(lastDate);
final difference = DateTime.now().difference(lastDonationDate).inDays; return difference >= 180 ? "Available" : "Not Available";
}

// Color for status text
Color getStatusColor(String status) {
return status == "Available" ? Colors.green : Colors.red;
}

@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text("Smart Blood Donation Tracker"), backgroundColor: Colors.red,
),
body: Padding(
padding: const EdgeInsets.all(20.0), child: Column(
children: [ const Row(
mainAxisAlignment: MainAxisAlignment.center, children: [
Icon(Icons.bloodtype, color: Colors.red, size: 28), SizedBox(width: 8),
Text(
"Smart Blood Donation Tracker",
style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: Colors.red),
),
],
),
const SizedBox(height: 10), const Text(
"Automatically updates donor availability every 6 months", style: TextStyle(fontSize: 14, color: Colors.black54),
),
const SizedBox(height: 25),

// Table Table(
border: TableBorder.all(color: Colors.grey.shade400), defaultVerticalAlignment: TableCellVerticalAlignment.middle, columnWidths: const {
0: FlexColumnWidth(2),
1: FlexColumnWidth(1.2),

2: FlexColumnWidth(1.5),
3: FlexColumnWidth(1.2),
},
children: [
// Header TableRow(
decoration: BoxDecoration(color: Colors.grey.shade200), children: const [
Padding(
padding: EdgeInsets.all(10),
child: Text("Donor Name", style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(10),
child: Text("Blood Group", style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(10),
child: Text("Last Donated", style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(10),
child: Text("Status", style: TextStyle(fontWeight: FontWeight.bold)),
),
],
),
// Data rows
for (var donor in donors) TableRow(
children: [ Padding(
padding: const EdgeInsets.all(10), child: Text(donor["name"]),
),
Padding(
padding: const EdgeInsets.all(10), child: Text(donor["bloodGroup"]),
),
Padding(
padding: const EdgeInsets.all(10), child: Text(
DateFormat('yyyy-MM-dd').format(DateTime.parse(donor["lastDonated"])),
),
),
Padding(
padding: const EdgeInsets.all(10), child: Text(
checkAvailability(donor["lastDonated"]), style: TextStyle(
color: getStatusColor(checkAvailability(donor["lastDonated"])), fontWeight: FontWeight.bold,
),

),
),
],
),
],
),
],
),
),
);
}
}

Donar Page:
import 'package:flutter/material.dart'; import 'package:intl/intl.dart';
class DonorPage extends StatefulWidget { const DonorPage({super.key});

@override
State<DonorPage> createState() => _DonorPageState();
}

class _DonorPageState extends State<DonorPage> { final _formKey = GlobalKey<FormState>();
final TextEditingController nameController = TextEditingController(); final TextEditingController cityController = TextEditingController(); String? selectedBloodGroup;
DateTime? pickedDate;
final List<Map<String, String>> donorList = []; void addDonor() {
if (_formKey.currentState!.validate() && pickedDate != null) { setState(() {
donorList.add({
"name": nameController.text, "bloodGroup": selectedBloodGroup!, "city": cityController.text,
"lastDonated": DateFormat('yyyy-MM-dd').format(pickedDate!),
});
nameController.clear(); cityController.clear(); selectedBloodGroup = null; pickedDate = null;
});
ScaffoldMessenger.of(context).showSnackBar(
const SnackBar(content: Text("Donor added successfully")),
);
} else { ScaffoldMessenger.of(context).showSnackBar(

const SnackBar(content: Text("Please fill all fields")),
);
}
}

@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text("Add Donor"), backgroundColor: Colors.red,
),
body: Padding(
padding: const EdgeInsets.all(20), child: Column(
children: [
// Form Form(
key: _formKey, child: Column( children: [
TextFormField(
controller: nameController, decoration: const InputDecoration( labelText: "Donor Name",
border: OutlineInputBorder(),
),
validator: (value) =>
value == null || value.isEmpty ? 'Enter name' : null,
),
const SizedBox(height: 15),

// Blood group dropdown DropdownButtonFormField<String>( value: selectedBloodGroup, decoration: const InputDecoration(
labelText: "Blood Group", border: OutlineInputBorder(),
),
items: ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
.map((bg) =>
DropdownMenuItem(value: bg, child: Text(bg)))
.toList(),
onChanged: (value) => setState(() { selectedBloodGroup = value;
}),
validator: (value) =>
value == null ? 'Select blood group' : null,
),
const SizedBox(height: 15),

// City

TextFormField( controller: cityController,
decoration: const InputDecoration( labelText: "City",
border: OutlineInputBorder(),
),
validator: (value) =>
value == null || value.isEmpty ? 'Enter city' : null,
),
const SizedBox(height: 15),

// Date Picker Row( children: [
Text(
pickedDate == null
? 'Select last donation date'
: DateFormat('yyyy-MM-dd').format(pickedDate!),
),
const Spacer(), IconButton(
icon: const Icon(Icons.calendar_today, color: Colors.red), onPressed: () async {
final p = await showDatePicker( context: context,
initialDate: DateTime.now(), firstDate: DateTime(2018), lastDate: DateTime.now(),
);
if (p != null) setState(() => pickedDate = p);
},
),
],
),
const SizedBox(height: 15),

ElevatedButton.icon( onPressed: addDonor,
icon: const Icon(Icons.add), label: const Text("Add Donor"), style: ElevatedButton.styleFrom( backgroundColor: Colors.red,
padding: const EdgeInsets.symmetric( vertical: 12, horizontal: 30),
),
),
],
),
),
const SizedBox(height: 20),

// Donor List

Expanded(
child: donorList.isEmpty
? const Center( child: Text(
"No donors added yet!",
style: TextStyle(color: Colors.grey),
),
)
: ListView.builder( itemCount: donorList.length, itemBuilder: (context, index) {
final donor = donorList[index]; return Card(
color: Colors.red.shade50, child: ListTile(
leading: const Icon(Icons.person, color: Colors.red), title: Text(donor["name"]!),
subtitle: Text(
"${donor["bloodGroup"]} | ${donor["city"]}\nLast Donated:
${donor["lastDonated"]}"),
isThreeLine: true, trailing: IconButton( icon:
const Icon(Icons.delete, color: Colors.black54), onPressed: () {
setState(() { donorList.removeAt(index);
});
},
),
),
);
},
),
),
],
),
),
);
}
}
Donar Tracker:
import 'package:flutter/material.dart'; import 'package:intl/intl.dart';

class DonorTrackerPage extends StatefulWidget { const DonorTrackerPage({super.key});
@override
State<DonorTrackerPage> createState() => _DonorTrackerPageState();
}

class _DonorTrackerPageState extends State<DonorTrackerPage> { final List<Map<String, dynamic>> donors = [
{"name": "Shaik Aneesa", "bloodGroup": "B+", "lastDonated": "2025-04-20"},
{"name": "Mohammed Rizwan", "bloodGroup": "O-", "lastDonated": "2025-07-10"},
{"name": "Ayesha Begum", "bloodGroup": "A+", "lastDonated": "2025-03-15"},
];

// Function to check donor availability (6 months rule) String checkAvailability(String date) {
final lastDate = DateTime.parse(date); final now = DateTime.now();
final differenceInMonths = (now.difference(lastDate).inDays / 30).floor(); if (differenceInMonths >= 6) {
return "Available";
} else {
return "Not Available";
}
}

@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text("Smart Blood Donation Tracker"), backgroundColor: Colors.red,
),
body: Padding(
padding: const EdgeInsets.all(16), child: Column(
crossAxisAlignment: CrossAxisAlignment.center, children: [
const SizedBox(height: 10),
const Icon(Icons.bloodtype, color: Colors.red, size: 40), const SizedBox(height: 10),
const Text(
"Smart Blood Donation Tracker",
style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold, color: Colors.red),
),
const SizedBox(height: 8), const Text(
"Automatically updates donor availability every 6 months", style: TextStyle(fontSize: 14, color: Colors.grey),
),
const SizedBox(height: 20),

// Table Header Table(
border: TableBorder.all(color: Colors.grey.shade400), columnWidths: const {
0: FlexColumnWidth(3),

1: FlexColumnWidth(2),
2: FlexColumnWidth(3),
3: FlexColumnWidth(2),
},
children: [ TableRow(
decoration: BoxDecoration(color: Colors.grey.shade200), children: const [
Padding(
padding: EdgeInsets.all(8.0),
child: Text('Donor Name', style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(8.0),
child: Text('Blood Group', style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(8.0),
child: Text('Last Donated', style: TextStyle(fontWeight: FontWeight.bold)),
),
Padding(
padding: EdgeInsets.all(8.0),
child: Text('Status', style: TextStyle(fontWeight: FontWeight.bold)),
),
],
),

// Dynamic Donor Rows for (var donor in donors) TableRow(
children: [ Padding(
padding: const EdgeInsets.all(8.0), child: Text(donor["name"]),
),
Padding(
padding: const EdgeInsets.all(8.0), child: Text(donor["bloodGroup"]),
),
Padding(
padding: const EdgeInsets.all(8.0), child: Text(
DateFormat('yyyy-MM-dd').format(DateTime.parse(donor["lastDonated"])),
),
),
Padding(
padding: const EdgeInsets.all(8.0), child: Text(
checkAvailability(donor["lastDonated"]), style: TextStyle(
color: checkAvailability(donor["lastDonated"]) == "Available"
? Colors.green

: Colors.red,
fontWeight: FontWeight.bold,
),
),
),
],
),
],
),
],
),
),
);
}
}
//	Home Page
import 'package:flutter/material.dart';

class HomePage extends StatelessWidget { const HomePage({super.key});
@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text('Smart Blood Donation Tracker'), backgroundColor: Colors.red,
actions: [ IconButton(
icon: const Icon(Icons.search, color: Colors.white), tooltip: 'Search Blood',
onPressed: () => Navigator.pushNamed(context, '/search'),
),
],
),
body: SingleChildScrollView( padding: const EdgeInsets.all(20.0), child: Column(
crossAxisAlignment: CrossAxisAlignment.center, children: [
const Text(
"Welcome to Smart Blood Donation Tracker", style: TextStyle(
fontSize: 22,
fontWeight: FontWeight.bold, color: Colors.red,
),
textAlign: TextAlign.center,
),
const SizedBox(height: 10), const Text(
"Track donors, monitor donation cycles, and respond to urgent requests efficiently.",

textAlign: TextAlign.center, style: TextStyle(fontSize: 16),
),
const SizedBox(height: 30),

// ✅ Dashboard info cards GridView.count( crossAxisCount: 2, shrinkWrap: true, crossAxisSpacing: 12,
mainAxisSpacing: 12,
physics: const NeverScrollableScrollPhysics(), children: const [
InfoCard(title: "Total Donors", value: "1250"), InfoCard(title: "Donations", value: "320"), InfoCard(title: "Blood Banks", value: "18"), InfoCard(title: "Urgent Requests", value: "5"),
],
),

const SizedBox(height: 40),

// ✅ Buttons section ElevatedButton.icon(
onPressed: () => Navigator.pushNamed(context, '/login'), icon: const Icon(Icons.login),
label: const Text("Login / Register"), style: ElevatedButton.styleFrom( backgroundColor: Colors.red, padding:
const EdgeInsets.symmetric(horizontal: 30, vertical: 12), shape: RoundedRectangleBorder(
borderRadius: BorderRadius.circular(10),
),
),
),
const SizedBox(height: 12),
OutlinedButton.icon(
onPressed: () => Navigator.pushNamed(context, '/search'), icon: const Icon(Icons.search),
label: const Text("Search Blood"), style: OutlinedButton.styleFrom( foregroundColor: Colors.red,
side: const BorderSide(color: Colors.red), padding:
const EdgeInsets.symmetric(horizontal: 30, vertical: 12), shape: RoundedRectangleBorder(
borderRadius: BorderRadius.circular(10),
),
),
),

import 'package:flutter/material.dart';

class HomePage extends StatelessWidget { const HomePage({super.key});
@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text('Smart Blood Donation Tracker'), backgroundColor: Colors.red,
actions: [ IconButton(
icon: const Icon(Icons.search, color: Colors.white), tooltip: 'Search Blood',
onPressed: () => Navigator.pushNamed(context, '/search'),
),
],
),
body: SingleChildScrollView( padding: const EdgeInsets.all(20.0), child: Column(
crossAxisAlignment: CrossAxisAlignment.center, children: [
const Text(
"Welcome to Smart Blood Donation Tracker", style: TextStyle(
fontSize: 22,
fontWeight: FontWeight.bold, color: Colors.red,
),
textAlign: TextAlign.center,
),
const SizedBox(height: 10), const Text(
"Track donors, monitor donation cycles, and respond to urgent requests efficiently.", textAlign: TextAlign.center,
style: TextStyle(fontSize: 16),
),
const SizedBox(height: 30),
@override
Widget build(BuildContext context) { return Card(
elevation: 3,
shadowColor: Colors.redAccent,
shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)), child: Padding(
padding: const EdgeInsets.all(16.0), child: Column(
mainAxisAlignment: MainAxisAlignment.center, children: [

Text( title,
style: const TextStyle( fontWeight: FontWeight.bold, color: Colors.red,
fontSize: 16,
),
),
const SizedBox(height: 8), Text(
value, style:
const TextStyle(fontSize: 22, fontWeight: FontWeight.w600),
),
],
),
),
);
}
}

//	Login Page
import 'package:flutter/material.dart';

class LoginPage extends StatefulWidget { const LoginPage({super.key});
@override
State<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends State<LoginPage> { final _formKey = GlobalKey<FormState>();
final TextEditingController emailController = TextEditingController(); final TextEditingController passwordController = TextEditingController();
@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text('Login'),
),
body: Padding(
padding: const EdgeInsets.all(20), child: Form(
key: _formKey, child: Column(
crossAxisAlignment: CrossAxisAlignment.start, children: [
const Center( child: Text(
"Login for Smart Blood Donation",

style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
),
),
const SizedBox(height: 20),

// Email field TextFormField(
controller: emailController, decoration: const InputDecoration( labelText: "Email",
border: OutlineInputBorder(),
),
validator: (value) {
if (value == null || value.isEmpty) { return 'Please enter your email';
}
return null;
},
),
const SizedBox(height: 15),

// Password field TextFormField(
controller: passwordController, decoration: const InputDecoration( labelText: "Password",
border: OutlineInputBorder(),
),
obscureText: true, validator: (value) {
if (value == null || value.isEmpty) { return 'Please enter your password';
}
return null;
},
),
const SizedBox(height: 25),

// Buttons Row(

ScaffoldMessenger.of(context).showSnackBar(
const SnackBar(content: Text("Profile updated successfully!")),
);
}

@override
Widget build(BuildContext context) { return Scaffold(
appBar: AppBar(
title: const Text("Profile"), backgroundColor: Colors.red,

actions: [ IconButton(
icon: Icon(_isEditing ? Icons.save : Icons.edit),	),
);
}
}

//	Regester Page
import 'package:flutter/material.dart';

class ProfilePage (
child: DropdownButton<String>( value: _bloodGroup, isExpanded: true,
items: ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
.map((bg) => DropdownMenuItem(value: bg, child: Text(bg)))
.toList(), onChanged: _isEditing
? (value) => setState(() {
_bloodGroup = value;
})
: null,
),
),		padding: const EdgeInsets.all(16	TextField( controller: _cityController,
decoration: const InputDecoration( labelText: "Enter City",
border: OutlineInputBorder(), prefixIcon: Icon(Icons.location_city),
),
),
const SizedBox(height: 12), ElevatedButton.icon( onPressed: _searchDonors, icon: const Icon(Icons.search), label: const Text("Search"),
style: ElevatedButton.styleFrom( backgroundColor: Colors.red,
minimumSize: const Size(double.infinity, 50),
),
),	);
},
),
),
],
),
),
);
}
}
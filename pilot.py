# Development-only observer. Never writes a transform.
event=b.add_event_override(pawn,'ReceiveTick',u.IntPoint(0,y+1400))
pulse=b.find_then_pin(event)
for i,(getter,converter) in enumerate([('self.K2_GetActorLocation','KismetStringLibrary.Conv_VectorToString'),('self.GetControlRotation','KismetStringLibrary.Conv_RotatorToString')]):
 yy=y+1570+480*i
 src=node(getter,150,yy)
 convert=node(converter,480,yy)
 connect(out(src),b.list_input_pins(convert)[-1])
 msg=node('KismetSystemLibrary.PrintString',940+i*580,yy)
 pulse=call(pulse,msg)
 connect(out(convert),inp(msg,'InString'))
 val(msg,'bPrintToScreen','false');val(msg,'bPrintToLog','true')

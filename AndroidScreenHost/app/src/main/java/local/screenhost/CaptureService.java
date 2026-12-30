package local.screenhost;
import android.app.*; import android.content.*; import android.os.*;
public class CaptureService extends Service {
 public IBinder onBind(Intent i){return null;}
 public int onStartCommand(Intent i,int f,int id){
 NotificationManager n=getSystemService(NotificationManager.class); n.createNotificationChannel(new NotificationChannel("capture","Трансляция",NotificationManager.IMPORTANCE_LOW));
 startForeground(1,new Notification.Builder(this,"capture").setSmallIcon(android.R.drawable.ic_menu_camera).setContentTitle("Android Screen Host").setContentText("Захват экрана активен").build());
 return START_NOT_STICKY;
 }
}
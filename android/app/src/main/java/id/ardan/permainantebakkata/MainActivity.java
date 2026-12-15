package id.ardan.permainantebakkata;
import android.app.*;
import android.graphics.Color;
import android.os.Bundle;
import android.view.Gravity;
import android.widget.*;
import java.util.*;

public class MainActivity extends Activity {
    Ui ui; String category="Hewan",word="",message="";Set<Character> guessed=new HashSet<>();
    int lives=6,score=0;boolean finished;
    final Map<String,String[]> words=new LinkedHashMap<>();
    protected void onCreate(Bundle b){super.onCreate(b);ui=new Ui(this,Color.rgb(194,65,12));
      getWindow().setStatusBarColor(ui.bg);getWindow().setNavigationBarColor(ui.bg);
      words.put("Hewan",new String[]{"KUCING","GAJAH","HARIMAU","KELINCI","BURUNG","IKAN","KUDA","SINGA"});
      words.put("Buah",new String[]{"MANGGA","PISANG","RAMBUTAN","DURIAN","SEMANGKA","APEL","JERUK","NANAS"});
      words.put("Makanan",new String[]{"RENDANG","SATE","BAKSO","NASI","MIE","SOTO","GADO","PECEL"});
      words.put("Kota",new String[]{"KEDIRI","SURABAYA","JAKARTA","BANDUNG","MALANG","SEMARANG","YOGYAKARTA","MEDAN"});
      words.put("Benda",new String[]{"BUKU","MEJA","KURSI","LAMPU","SEPEDA","TAS","PINTU","JENDELA"});
      newGame();render();}
    void newGame(){String[] list=words.get(category);word=list[new Random().nextInt(list.length)];
      guessed.clear();lives=6;finished=false;message="Tebak satu huruf.";}
    void render(){LinearLayout c=ui.column();ui.header(c,"?","Tebak Kata","Hangman bahasa Indonesia");
      LinearLayout chips=ui.row();for(String cat:words.keySet()){Button b=cat.equals(category)?ui.primary(cat):ui.secondary(cat);
        b.setTextSize(12);b.setPadding(ui.dp(8),0,ui.dp(8),0);b.setOnClickListener(v->{category=cat;newGame();render();});
        LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,ui.dp(42),1);p.setMargins(0,0,ui.dp(6),0);chips.addView(b,p);}
      ui.add(c,chips);ui.space(c,18);
      LinearLayout card=ui.card();card.setGravity(Gravity.CENTER_HORIZONTAL);
      TextView hearts=ui.text(repeat("●",lives)+repeat("○",6-lives),18,ui.accent,true);hearts.setGravity(Gravity.CENTER);card.addView(hearts);
      TextView tiles=ui.text(display(),30,ui.ink,true);tiles.setGravity(Gravity.CENTER);tiles.setLetterSpacing(0.08f);
      tiles.setPadding(0,ui.dp(14),0,ui.dp(8));card.addView(tiles);
      TextView msg=ui.text(message,14,ui.muted,false);msg.setGravity(Gravity.CENTER);card.addView(msg);
      TextView sc=ui.text("Skor "+score,13,ui.muted,true);sc.setGravity(Gravity.CENTER);sc.setPadding(0,ui.dp(8),0,0);card.addView(sc);
      ui.add(c,card);ui.space(c,18);
      String letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ";
      for(int start=0;start<letters.length();start+=7){LinearLayout row=ui.row();
        for(int i=start;i<Math.min(start+7,letters.length());i++){char ch=letters.charAt(i);
          Button b=ui.secondary(String.valueOf(ch));b.setTextSize(14);b.setPadding(0,0,0,0);
          b.setEnabled(!guessed.contains(ch)&&!finished);b.setAlpha(b.isEnabled()?1f:0.35f);
          b.setOnClickListener(v->guess(ch));LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(0,ui.dp(48),1);
          p.setMargins(0,0,ui.dp(6),ui.dp(6));row.addView(b,p);}
        ui.add(c,row);}
      Button again=ui.primary(finished?"Main lagi":"Kata baru");again.setOnClickListener(v->{newGame();render();});ui.add(c,again,10);
      setContentView(ui.screen(c,null));}
    String display(){StringBuilder sb=new StringBuilder();for(char ch:word.toCharArray())
      sb.append(guessed.contains(ch)||finished?ch:"_").append(' ');return sb.toString().trim();}
    void guess(char ch){guessed.add(ch);if(word.indexOf(ch)>=0){message="Benar, huruf "+ch+" ada.";
        boolean won=true;for(char x:word.toCharArray())if(!guessed.contains(x))won=false;
        if(won){finished=true;score+=10+lives*2;message="Kamu menang. Kata: "+word;}}
      else{lives--;message="Huruf "+ch+" tidak ada.";if(lives<=0){finished=true;message="Kesempatan habis. Kata: "+word;}}
      render();}
    String repeat(String s,int n){StringBuilder sb=new StringBuilder();for(int i=0;i<n;i++)sb.append(s);return sb.toString();}
}

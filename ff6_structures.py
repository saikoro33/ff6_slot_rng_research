from enum import Flag,Enum, auto
import json

CharactorList=[
"ティナ",
"ロック",
"カイエン",
"シャドウ",
"エドガー",
"マッシュ",
"セリス",
"ストラゴス",
"リルム",
"セッツァー",
"モグ",
"ガウ",
"ゴゴ",
"ウーマロ",
"バナン",
"レオ",
"??????",
"??????",
"モグリン",
"モグプウ",
"モグッチ",
"モルル",
"モグタン",
"モグール",
"モグシン",
"モグポン",
"ムグムグ",
"ズモモグ",
"モグ",
"??????",
"マディン",
"??????",
"ウェッジ",
"ビックス",
"？",
"？",
"？",
"？",
"？",
"？",
"？",
"ケフカ",
"ケフカ",
"ケフカ",
"ケフカ",
"ケフカ",
"ケフカ",
"ケフカ",
"トルク",
"ジェイド",
"カスター",
"ファビアン",
"ディック",
"サラ",
"ケイス",
"シィル",
"ライ",
"ライク",
"ランス",
"バブ",
"ぺたぺた",
"たうー",
"ビクター",
"ホー",
]
ItemList=[
"ダガー",
"ミスリルナイフ",
"マインゴーシュ",
"エアナイフ",
"とうぞくのナイフ",
"アサシンダガー",
"マンイーター",
"ソードブレーカー",
"グラディウス",
"バリアントナイフ",
"ミスリルソード",
"グレートソード",
"ルーンブレイド",
"フレイムタン",
"アイスブランド",
"サンダーブレード",
"バスタードソード",
"ブレイクブレイド",
"ブラッドソード",
"エンハンスソード",
"クリスタルソード",
"ファルシオン",
"ソウルセイバー",
"オーガニクス",
"エクスカリバー",
"ざんてつけん",
"ライトブリンガー",
"ラグナロク",
"アルテマウェポン",
"ミスリルスピア",
"トライデント",
"ヘヴィランス",
"パルチザン",
"ホーリーランス",
"ゴールデンスピア",
"グローランス",
"さごじょうのやり",
"くない",
"こだち",
"さくらふぶき",
"さすけのかたな",
"いちげきのやいば",
"かげぬい",
"あしゅら",
"こてつ",
"きくいちもんじ",
"かぜきりのやいば",
"むらさめ",
"まさむね",
"あめのむらくも",
"むつのかみ",
"ヒールロッド",
"ミスリルロッド",
"ほのおのロッド",
"こおりのロッド",
"いかづちのロッド",
"ポイズンロッド",
"ホーリーロッド",
"グラビティロッド",
"パニッシャー",
"ウィザードロッド",
"チョコボのふで",
"ダビンチのふで",
"マジカルブラシ",
"レインボーブラシ",
"しゅりけん",
"ふうましゅりけん",
"かざぐるま",
"チェインフレイル",
"えんげつりん",
"モーニングスター",
"ブーメラン",
"ライジングサン",
"ホークアイ",
"ボーンクラブ",
"スナイパー",
"ウィングエッジ",
"カード",
"ダーツ",
"しにがみのカード",
"いちげきのダーツ",
"ダイス",
"イカサマのダイス",
"メタルナックル",
"ミスリルクロー",
"カイザーナックル",
"ダーククロー",
"バーニンナックル",
"ドラゴンクロー",
"タイガーファング",
"バックラー",
"ラージシールド",
"ミスリルシールド",
"ゴールドシールド",
"イージスのたて",
"ダイアのたて",
"フレイムシールド",
"アイスシールド",
"らいじんのたて",
"クリスタルのたて",
"げんじのたて",
"こうらのたて",
"ちぬられたたて",
"えいゆうのたて",
"フォースシールド",
"かわのぼうし",
"ヘアバンド",
"はねつきぼうし",
"ベレーぼう",
"さんかくぼうし",
"バンダナ",
"アイアンヘルム",
"ヒュプノクラウン",
"しさいのぼうし",
"グリーンベレー",
"ねじりはちまき",
"ミスリルヘルム",
"ティアラ",
"ゴールドヘルム",
"タイガーマスク",
"レッドキャップ",
"しんぴのヴェール",
"サークレット",
"ロイヤルクラウン",
"ダイアのかぶと",
"くろずきん",
"クリスタルヘルム",
"ちかいのヴェール",
"ネコみみフード",
"げんじのかぶと",
"いばらのかんむり",
"さら",
"レザーアーマー",
"もめんのローブ",
"けんぽうぎ",
"アイアンアーマー",
"シルクのローブ",
"ミスリルプレート",
"しのびのころも",
"ホワイトドレス",
"ミスリルメイル",
"だいちのころも",
"ミラージュベスト",
"ゴールドアーマー",
"ちからだすき",
"ひかりのローブ",
"ダイアのむねあて",
"レッドジャケット",
"フォースアーマー",
"ダイアのよろい",
"くろしょうぞく",
"どうしのローブ",
"クリスタルメイル",
"プリンセスドレス",
"げんじのよろい",
"アーマーガッパ",
"ミネルバビスチェ",
"ゴロネコスーツ",
"チョコボスーツ",
"モーグリスーツ",
"ナッツンスーツ",
"ベヒーモスーツ",
"スノーマフラー",
"ブラストボイス",
"バイオブラスト",
"サンビーム",
"かいてんのこぎり",
"ウイークメーカー",
"ドリル",
"エアアンカー",
"オートボウガン",
"かとん",
"すいとん",
"らいじん",
"このはがくれ",
"かげぶんしん",
"ぎんぶちめがね",
"ほしのペンダント",
"やすらぎのゆびわ",
"アミュレット",
"ホワイトケープ",
"ジュエルリング",
"フェアリーリング",
"バリアリング",
"ミスリルのこて",
"プロテクトリング",
"エルメスのくつ",
"リフレクトリング",
"てんしのはね",
"てんしのゆびわ",
"ナイトのこころえ",
"りゅうきしのくつ",
"そよかぜのマント",
"プリンセスリング",
"のろいのゆびわ",
"イヤリング",
"きょじんのこて",
"ふぶきのオーブ",
"いかりのリング",
"とうぞくのうでわ",
"まもりのうでわ",
"ブレイブリング",
"リボン",
"マッスルベルト",
"クリスタルオーブ",
"きんのかみかざり",
"スリースターズ",
"とうぞくのこて",
"ガントレット",
"げんじのこて",
"ハイパーリスト",
"かいでんのあかし",
"みきりのじゅず",
"ブラックベルト",
"へいじのじって",
"だんちょうのヒゲ",
"ソウルオブサマサ",
"ひりゅうのつの",
"くんしょう",
"かたみのゆびわ",
"セーフティビット",
"ししゃのゆびわ",
"モルルのおまもり",
"たいまのうでわ",
"ミラクルシューズ",
"アラームピアス",
"はやてのかんざし",
"スナイパーアイ",
"グロウエッグ",
"タマのすず",
"ダッシューズ",
"リネームカード",
"ポーション",
"ハイポーション",
"エクスポーション",
"エーテル",
"エーテルターボ",
"エーテルスーパー",
"エリクサー",
"ラストエリクサー",
"フェニックスのお",
"せいすい",
"どくけし",
"めぐすり",
"きんのはり",
"ばんのうやく",
"ねぶくろ",
"テント",
"イエローチェリー",
"ませきのかけら",
"スーパーボール",
"やまびこえんまく",
"けむりだま",
"テレポストーン",
"ほしにく",
"すで",
]
MonsterList=[
"ガード",
"ていこくへい",
"じゅうそうへい",
"ニンジャ",
"サムライ",
"ボルゲーゼ",
"マグナローダーズ",
"ようじんぼう",
"クラウド",
"ミスティ",
"アルジャッブル",
"ザグレム",
"アポクリファ",
"ブラックフォース",
"エンゼルウィスパ",
"オーバーソウル",
"デッドリーボーン",
"コマンダー",
"ムー",
"ウェアラット",
"ストールンベア",
"ベルモーダー",
"ムードスード",
"リフィーバニー",
"ストレイキャット",
"シルバリオ",
"ドーベルマン",
"メガロドルク",
"ボス",
"ブリアレオス",
"ライジングビスト",
"キマイラ",
"ベヒーモス",
"ファーブニル",
"レッサーロプロス",
"ドラゴンフォシル",
"ホーリードラゴン",
"まじんりゅう",
"ブラキオレイドス",
"ティラノサウルス",
"ブラックウィンド",
"エピオルニス",
"ヴァルチャー",
"バセジアータ",
"ゾッカ",
"トラッパー",
"エポクスプレス",
"セレイドホッパー",
"デルタビートル",
"キラーマンティス",
"テラリウム",
"ロフレシュメドウ",
"プレランタール",
"バンパイアソーン",
"カルタグラ",
"ジークフリード",
"イプルクラップル",
"シビルアモル",
"ディオルベーダ",
"リーチフロッグ",
"リザード",
"リトワールビッヘ",
"スラッグクロウラ",
"ヘルズハーレー",
"テュポーン",
"オニオン",
"まどうアーマー",
"スカイアーマー",
"サテライト",
"アームドウェポン",
"スピリッツァー",
"プリン",
"ロゲノイア",
"ハンプティ",
"コジャ",
"ドゥドゥフェドゥ",
"サボテンダー",
"ハイウェイ",
"ヴァイス",
"ボム",
"ナラカミーチェ",
"ルナティス",
"ベールダンス",
"ヒルギガース",
"トンベリ",
"マジックポット",
"ムーバ",
"フィガロリザード",
"デボアハーン",
"アスピランス",
"ゴースト",
"クロウラ",
"デザートソーサー",
"アラクラン",
"アクティニオン",
"サンドホース",
"ダークサイド",
"モルボル",
"デミウルオク",
"フォーパー",
"ガードリーダー",
"そうちょう",
"ジェネラル",
"インビジブル",
"カムイ",
"ウォーロック",
"ヴァージニティ",
"ジョーカー",
"モータードライブ",
"サタン",
"ポーカー",
"エナジーデーモン",
"マーハディーバ",
"ベクタハウンド",
"ピーピングベア",
"スタナー",
"ソラト",
"デストロイダー",
"シピーラビット",
"クアールキャット",
"ブラッドファング",
"バウンドハンター",
"ゴルギアス",
"ドン",
"ムルフシュ",
"バルーンビスト",
"ゴーキマイラ",
"キングベヒーモス",
"ベクタリトス",
"ワイバーン",
"ドラゴンゾンビ",
"ドラゴン",
"オールドドラゴン",
"ウェアドドラゴン",
"セルピアス",
"スプリンター",
"レネルジア",
"マルコシアス",
"グルームウィンド",
"ドロップ",
"ブレインシュガー",
"グラスウィルム",
"ルリダン",
"トゥカッター",
"パララディア",
"アンテサンサン",
"マインボール",
"ウロボロス",
"アクロフィーズ",
"シュミット",
"デバウアー",
"キャンサー",
"ギガントード",
"バジリスク",
"チキンメデューサ",
"ランドウォーム",
"トライアライド",
"プルトアーマー",
"オニオンダッシュ",
"ヘビーアーマー",
"チェイサー",
"ガンマ",
"パウポリウム",
"ねむれるしし",
"ミスフィト",
"クリーチャー",
"エヌオー",
"ディープアイ",
"アンシリーコート",
"ネックハンター",
"グレネード",
"チャーミーライド",
"パンドラ",
"ネイショリズム",
"ギガントス",
"マグナローダーズ",
"リカオン",
"パラサイト",
"アースプロテクタ",
"アンタレス",
"アネモーヌ",
"ムーンフォルム",
"スペクター",
"モルボルグレート",
"ボナコン",
"オケアノス",
"リビングデッド",
"デスペナルティー",
"フェイズ",
"アウトサイダー",
"ココ",
"ゼウェアク",
"ナイトウォーカー",
"あくまのきし",
"しんえいたい",
"キュアローター",
"ウィザード",
"オリエントデビル",
"イルルカンカシュ",
"サージェント",
"アスピドケロン",
"ノーティ",
"ルナドック",
"ベルゼキュー",
"カラドリウス",
"ツァマキエル",
"ルガヴィ",
"リン",
"ランドグリヨン",
"ゴエティア",
"グランインセクト",
"ボギー",
"プルシャ",
"ブラックドラゴン",
"アダマンキャリー",
"ダンテ",
"プラチナドラゴン",
"デュエルアーマー",
"サイコ",
"ムース",
"コープス",
"パニッシャー",
"バルーン",
"ガブルデガック",
"グランベヒーモス",
"スコーピオン",
"カオスドラゴン",
"スピットファイア",
"ベクタキマイラ",
"リッチ",
"ルク",
"マグナローダーズ",
"バグ",
"シーフラワー",
"アーマーベース",
"プワゾンベンヌ",
"ガリュプデス",
"ジャンク",
"マンドレイク",
"ヴァレオル",
"アムドゥスキアス",
"ネクロマンサー",
"グラシャラボラス",
"マグナローダーズ",
"ワイルドラット",
"ビックベア",
"イノセント",
"クリュメヌス",
"ガルム",
"ダイダロス",
"バールゼフォン",
"アーリマン",
"デスマシーン",
"メタルヒットマン",
"イオ",
"トンベリーズ",
"ユミール",
"プレゼンター",
"メガアーマー",
"バルガス",
"ディッグアーマー",
"プロメテウス",
"まれっしゃ",
"ダダルマー",
"シヴァ",
"イフリート",
"ナンバー024",
"ナンバー128",
"インフェルノ",
"クレーン",
"クレーン",
"ゆきおとこ",
"ゆきおとこ",
"ガーディアン",
"ガーディアン",
"エアフォース",
"なぞのげんじゅう",
"なぞのげんじゅう",
"フレイムイーター",
"アルテマウェポン",
"ネラパ",
"キングベヒーモス",
"ケフカ",
"しょくしゅ",
"デュラハン",
"デスゲイズ",
"チャダルヌーク",
"レーヴ",
"ソーニョ",
"スエーニョ",
"アレクソウル",
"ヒドゥン",
"サムライソウル",
"まほうレベル30",
"エレボス",
"まじん",
"めがみ",
"きしん",
"ケフカ",
"まほうレベル40",
"オルトロス",
"オルトロス",
"オルトロス",
"テュポーン",
"まほうレベル20",
"ジークフリード",
"まほうレベル10",
"まほうレベル50",
"ヘッド",
"ユミールヘッド",
"ジャイアント",
"カイザードラゴン",
"トンベリマスター",
"まほうレベル60",
"しょうにん",
"はだか",
"しょくしゅ",
"しょくしゅ",
"しょくしゅ",
"ライトブレード",
"レフトブレード",
"ラフ",
"ケトゥ",
"まほうレベル70",
"ヴァリガルマンダ",
"レーザーほう",
"ビット",
"ミサイルポット",
"チャダルヌーク",
"フリーズドラゴン",
"ケフカ",
"ストームドラゴン",
"アースドラゴン",
"イプー",
"たいちょう",
"ソルジャー",
"イエロードラゴン",
"スカルドラゴン",
"ブルードラゴン",
"レッドドラゴン",
"オピニンクス",
"リゾーパス",
"ぼうれい",
"みじかいうで",
"ながいうで",
"かお",
"とら",
"きかい",
"まほう",
"なぐる",
"まりあ",
"ねむり",
"エレボス",
"エレボス",
"エレボス",
"まほうレベル80",
"まほうレベル90",
"プロトアーマー",
"マジックマスター",
"ソウルセイバー",
"オルトロス",
"ノーデ",
"フンババ",
"フンババ",
"フンババ",
"フンババ",
"",
"",
"",
"ゾーンイーター",
"",
"",
"",
"かきゅうへいし",
"しかん",
"",
"",
"ていこくへい",
"",
"",
"",
"アルテマバスター",
"",
"",
]
MagicList={
0x00:"ファイア",
0x01:"ブリザド",
0x02:"サンダー",
0x03:"ポイズン",
0x04:"ドレイン",
0x05:"ファイラ",
0x06:"ブリザラ",
0x07:"サンダラ",
0x08:"バイオ",
0x09:"ファイガ",
0x0A:"ブリザガ",
0x0B:"サンダガ",
0x0C:"ブレイク",
0x0D:"デス",
0x0E:"ホーリー",
0x0F:"フレア",
0x10:"グラビデ",
0x11:"グラビガ",
0x12:"デジョン",
0x13:"メテオ",
0x14:"アルテマ",
0x15:"クエイク",
0x16:"トルネド",
0x17:"メルトン",
0x18:"ライブラ",
0x19:"スロウ",
0x1A:"ラスピル",
0x1B:"サイレス",
0x1C:"プロテス",
0x1D:"スリプル",
0x1E:"コンフュ",
0x1F:"ヘイスト",
0x20:"ストップ",
0x21:"バーサク",
0x22:"レビテト",
0x23:"カッパー",
0x24:"リフレク",
0x25:"シェル",
0x26:"バニシュ",
0x27:"ヘイスガ",
0x28:"スロウガ",
0x29:"アスピル",
0x2A:"テレポ",
0x2B:"クイック",
0x2C:"デスペル",
0x2D:"ケアル",
0x2E:"ケアルラ",
0x2F:"ケアルガ",
0x30:"レイズ",
0x31:"アレイズ",
0x32:"ポイゾナ",
0x33:"エスナ",
0x34:"リジェネ",
0x35:"リレイズ",
0x36:"ラムウ",
0x37:"イフリート",
0x38:"シヴァ",
0x39:"セイレーン",
0x3A:"ミドガルズオルム",
0x3B:"カトブレパス",
0x3C:"マディン",
0x3D:"ビスマルク",
0x3E:"ケット・シー",
0x3F:"ケーツハリー",
0x40:"ヴァリガルマンダ",
0x41:"オーディン",
0x42:"ライディーン",
0x43:"バハムート",
0x44:"アレクサンダー",
0x45:"ジハード",
0x46:"ラグナロック",
0x47:"キリン",
0x48:"ゾーナ・シーカー",
0x49:"カーバンクル",
0x4A:"ファントム",
0x4B:"セラフィム",
0x4C:"ゴーレム",
0x4D:"ユニコーン",
0x4E:"フェンリル",
0x4F:"ラクシュミ",
0x50:"フェニックス",
0x51:"かとん",
0x52:"すいとん",
0x53:"らいじん",
0x54:"ふぶき",
0x55:"ジョーカーデス",
0x56:"必殺剣　空",
0x57:"必殺剣　虎",
0x58:"必殺剣　舞",
0x59:"必殺剣　龍",
0x5A:"必殺剣　月",
0x5B:"必殺剣　烈",
0x5C:"必殺剣　断",
0x5D:"ばくれつけん",
0x5E:"オーラキャノン",
0x5F:"メテオストライク",
0x60:"ほうおうのまい",
0x61:"チャクラ",
0x62:"しんくうは",
0x63:"スパイラルソウル",
0x64:"むげんとうぶ",
0x65:"かまいたち",
0x66:"にっこうよく",
0x67:"このはらんぶ",
0x68:"しんりんよく",
0x69:"すなあらし",
0x6A:"ありじごく",
0x6B:"おにび",
0x6C:"ぼうれい",
0x6D:"がけくずれ",
0x6E:"ソニックブーム",
0x6F:"エルニーニョ",
0x70:"プラズマ",
0x71:"おとしあな",
0x72:"らくばん",
0x73:"スノーボール",
0x74:"なだれ",
0x75:"コカトリス",
0x76:"ウォンバット",
0x77:"ミーアキャット",
0x78:"バク",
0x79:"うりんこ",
0x7A:"あらいぐま",
0x7B:"どくがえる",
0x7C:"ゆきうさぎ",
0x7D:"バイオブラスト",
0x7E:"サンビーム",
0x7F:"チョコボラッシュ",
0x80:"ダイビング・ボム",
0x81:"セブンフラッシュ",
0x82:"メガショック",
0x83:"ファイアビーム",
0x84:"サンダービーム",
0x85:"ブリザービーム",
0x86:"バイオブラスター",
0x87:"ヒールフォース",
0x88:"コンフューザー",
0x89:"デジョネーター",
0x8A:"まどうミサイル",
0x8B:"しのせんこく",
0x8C:"しのルーレット",
0x8D:"だいかいしょう",
0x8E:"アクアブレス",
0x8F:"エアロガ",
0x90:"はりせんぼん",
0x91:"マイティガード",
0x92:"リベンジブラスト",
0x93:"ホワイトウィンド",
0x94:"レベル5デス",
0x95:"レベル4フレア",
0x96:"レベル3コンフュ",
0x97:"リフレク????",
0x98:"レベル?ホーリー",
0x99:"ほすうダメージ",
0x9A:"フォースフィルド",
0x9B:"かいおんぱ",
0x9C:"くさいいき",
0x9D:"ゆうごう",
0x9E:"はもん",
0x9F:"いしつぶて",
0xA0:"クエーサー",
0xA1:"グランドトライン",
0xA2:"じばく",
0xA3:"カッパソング",
0xA4:"とうめい",
0xA5:"どくぎり",
0xA6:"ガストスモーク",
0xA7:"せんこうだん",
0xA8:"こもりうた",
0xA9:"さんせいう",
0xAA:"こんらん",
0xAB:"メガバーサク",
0xAC:"ちんもく",
0xAD:"ネット",
0xAE:"ねんえきネバネバ",
0xAF:"デルタアタック",
0xB0:"からみつき",
0xB1:"ブラスター",
0xB2:"だいせんぷう",
0xB3:"ファイアーボール",
0xB4:"アトミックレイ",
0xB5:"まどうレーザー",
0xB6:"かくさんレーザー",
0xB7:"はどうほう",
0xB8:"1まんボルト",
0xB9:"100まんボルト",
0xBA:"ブリザード",
0xBB:"ぜったいれいど",
0xBC:"マグニチュード8",
0xBD:"きゅうしゅう",
0xBE:"フラッシュレイン",
0xBF:"まどうバリアー",
0xC0:"こころないてんし",
0xC1:"バリアチェンジ",
0xC2:"とうそう",
0xC3:"じゅうりょく50",
0xC4:"マインドブラスト",
0xC5:"ノーザンクロス",
0xC6:"フレアスター",
0xC7:"あいのせんこく",
0xC8:"ほかく",
0xC9:"じばてんかん",
0xCA:"ターゲッティング",
0xCB:"はないき",
0xCC:"サザンクロス",
0xCD:"ランチャー",
0xCE:"ゆうわく",
0xCF:"フリジングダスト",
0xD0:"たこあし",
0xD1:"ハイパードライブ",
0xD2:"トライン",
0xD3:"まかいのきてき",
0xD4:"グラビティーボム",
0xD5:"すいこみ",
0xD6:"ディスアスター",
0xD7:"メタルカッター",
0xD8:"ボムベアラー",
0xD9:"しょうかえき",
0xDA:"ヒューリー",
0xDB:"なげすてる",
0xDC:"クラウディヘヴン",
0xDD:"ミサイル",
0xDE:"ミッシング",
0xDF:"メテオ",
0xE0:"リベンジャー",
0xE1:"ポルターガイスト",
0xE2:"きょうふのしせん",
0xE3:"しょうげきは",
0xE4:"かえん",
0xE5:"ソウルアウト",
0xE6:"れっぷうさつ",
0xE7:"シャムシール",
0xE8:"ヘールストーン",
0xE9:"セイントビーム",
0xEA:"フンババブレス",
0xEB:"ライフシェイバー",
0xEC:"ファイアウォール",
0xED:"ランドスライド",
0xEE:"たたかう",
0xEF:"とくしゅ",
0xF0:"ライオットソード",
0xF1:"ミラージュダイブ",
0xF2:"つばめがえし",
0xF3:"シャドウファング",
0xF4:"ロイヤルショック",
0xF5:"タイガーブレイク",
0xF6:"スピニングエッジ",
0xF7:"セバーソウル",
0xF8:"スタープリズム",
0xF9:"ブラッディカード",
0xFA:"モーグリらんぶ",
0xFB:"おしおきメテオ",
0xFC:"ハウンドタックル",
0xFD:"ワイルドファング",
0xFE:"ミシディアうさぎ",
0xFF:"みしようちゃんよ",
}
FF6Char=[
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"バ",
"ば",
"ビ",
"び",
"ブ",
"ぶ",
"ベ",
"べ",
"ボ",
"ぼ",
"ガ",
"が",
"ギ",
"ぎ",
"グ",
"ぐ",
"ゲ",
"げ",
"ゴ",
"ご",
"ザ",
"ざ",
"ジ",
"じ",
"ズ",
"ず",
"ゼ",
"ぜ",
"ゾ",
"ぞ",
"ダ",
"だ",
"ヂ",
"ぢ",
"ヅ",
"づ",
"デ",
"で",
"ド",
"ど",
"ヴ",
"パ",
"ぱ",
"ピ",
"ぴ",
"プ",
"ぷ",
"ペ",
"ぺ",
"ポ",
"ぽ",
"0",
"1",
"2",
"3",
"4",
"5",
"6",
"7",
"8",
"9",
"Ｍ",
"Ｈ",
"Ｐ",
"ハ",
"は",
"ヒ",
"ひ",
"フ",
"ふ",
"ヘ",
"へ",
"ホ",
"ほ",
"カ",
"か",
"キ",
"き",
"ク",
"く",
"ケ",
"け",
"コ",
"こ",
"サ",
"さ",
"シ",
"し",
"ス",
"す",
"セ",
"せ",
"ソ",
"そ",
"タ",
"た",
"チ",
"ち",
"ツ",
"つ",
"テ",
"て",
"ト",
"と",
"ウ",
"う",
"ア",
"あ",
"イ",
"い",
"エ",
"え",
"オ",
"お",
"ナ",
"な",
"ニ",
"に",
"ヌ",
"ぬ",
"ネ",
"ね",
"ノ",
"の",
"マ",
"ま",
"ミ",
"み",
"ム",
"む",
"メ",
"め",
"モ",
"も",
"ラ",
"ら",
"リ",
"り",
"ル",
"る",
"レ",
"れ",
"ロ",
"ろ",
"ヤ",
"や",
"ユ",
"ゆ",
"ヨ",
"よ",
"ワ",
"わ",
"ン",
"ん",
"ヲ",
"を",
"ッ",
"っ",
"ャ",
"ゃ",
"ュ",
"ゅ",
"ョ",
"ょ",
"ァ",
"ー",
"ィ",
"…",
"ゥ",
"！",
"ェ",
"？",
"ォ",
"、",
"／",
"：",
"「",
"」",
"。",
"＋",
"『",
"（",
"）",
"×",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"・",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"■",
"×",
]

def to_ff6_text(bytes:bytes):
    return "".join(FF6Char[x] for x in bytes if x!=0xff)
def text_to_ff6(text:str):
    return bytes(FF6Char.index(x) for x in text)

print(text_to_ff6("ファイア"))
print(text_to_ff6("ブリザド"))
class Elements(Flag):
    Fire=auto()
    Ice=auto()
    Lightning=auto()
    Poison=auto()
    Wind=auto()
    Pearl=auto()
    Earth=auto()
    Water=auto()

    def __iter__(self):
        mapping = {
            Elements.Fire: "炎",
            Elements.Ice: "氷",
            Elements.Lightning: "雷",
            Elements.Poison: "毒",
            Elements.Wind: "風",
            Elements.Pearl: "聖",
            Elements.Earth: "地",
            Elements.Water: "水",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

#test=Elements(Elements.Fire | Elements.Ice | Elements.Lightning)
#test=Elements(0x82)
#print(test)
#print(list(test))

class Stats(Enum):
    Vigor=auto()
    Speed=auto()
    Stamina=auto()
    MagicPower=auto()
    Attack=auto()
    Defence=auto()
    Evasion=auto()
    MagicDefence=auto()
    MagicEvasion=auto()



class StatusEffect1(Flag):
    Dark=auto()
    Zombie=auto()
    Poison=auto()
    MagiTek=auto()
    Clear=auto()
    Imp=auto()
    Petrify=auto()
    Fatal=auto()
    def __iter__(self):
        mapping = {
            StatusEffect1.Dark: "暗闇",
            StatusEffect1.Zombie: "ゾンビ",
            StatusEffect1.Poison: "毒",
            StatusEffect1.MagiTek: "魔道アーマー",
            StatusEffect1.Clear: "透明",
            StatusEffect1.Imp: "カッパ",
            StatusEffect1.Petrify: "石化",
            StatusEffect1.Fatal: "即死",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class StatusEffect2(Flag):
    Condemned=auto()
    NearFatal=auto()
    Image=auto()
    Mute=auto()
    Berserk=auto()
    Muddled=auto()
    Seizure=auto()
    Psyche=auto()
    def __iter__(self):
        mapping = {
            StatusEffect2.Condemned: "宣告",
            StatusEffect2.NearFatal: "瀕死",
            StatusEffect2.Image: "分身",
            StatusEffect2.Mute: "沈黙",
            StatusEffect2.Berserk: "バーサク",
            StatusEffect2.Muddled: "混乱",
            StatusEffect2.Seizure: "スリップ",
            StatusEffect2.Psyche: "睡眠",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))
class StatusEffect3(Flag):
    Float=auto()
    Regen=auto()
    Slow=auto()
    Haste=auto()
    Stop=auto()
    Shell=auto()
    Safe=auto()
    Reflect=auto()
    def __iter__(self):
        mapping = {
            StatusEffect3.Float:"レビテト",
            StatusEffect3.Regen:"リジェネ",
            StatusEffect3.Slow:"スロウ",
            StatusEffect3.Haste:"ヘイスト",
            StatusEffect3.Stop:"ストップ",
            StatusEffect3.Shell:"シェル",
            StatusEffect3.Safe:"プロテス",
            StatusEffect3.Reflect:"リフレク",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))
class StatusEffect4(Flag):
    Unk_00=auto()
    Freeze=auto()
    Reraise=auto()
    Unk_01=auto()
    Unk_02=auto()
    Ridatu=auto()
    Unk_03=auto()
    Float=auto()
    def __iter__(self):
        mapping = {
            StatusEffect4.Freeze:"凍結",
            StatusEffect4.Reraise:"リレイズ",
            StatusEffect4.Ridatu:"離脱",
            #StatusEffect4.Float:"レビテト？",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class StatusEffect1_2:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect1 = StatusEffect1((data >> 8) & 0xFF)
        self.effect2 = StatusEffect2(data &  0xFF)
    def __iter__(self):
        return iter([*self.effect1, *self.effect2])
    def __str__(self) -> str:
        return str(list(self))
class StatusEffect1_3:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect1 = StatusEffect1((data >> 8) & 0xFF)
        self.effect3 = StatusEffect3(data &  0xFF)
    def __iter__(self):
        return iter([*self.effect1, *self.effect3])
    def __str__(self) -> str:
        return str(list(self))
class StatusEffect2_1:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect2 = StatusEffect2((data >> 8) & 0xFF)
        self.effect1 = StatusEffect1(data &  0xFF)
    def __iter__(self):
        return iter([*self.effect2, *self.effect1])
    def __str__(self) -> str:
        return str(list(self))
class StatusEffect2_3:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect2 = StatusEffect2((data >> 8) & 0xFF)
        self.effect3 = StatusEffect3(data &  0xFF)
    def __iter__(self):
        return iter([*self.effect2, *self.effect3])
    def __str__(self) -> str:
        return str(list(self))

class StatusEffect:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect1 = StatusEffect1((data >> 24) & 0xFF)
        self.effect2 = StatusEffect2((data >> 16) & 0xFF)
        self.effect3 = StatusEffect3((data >>  8) & 0xFF)
        self.effect4 = StatusEffect4(data & 0xFF)
        #self.effect3 = StatusEffect3((data >>  8) & 0xFF)
    def __iter__(self):
        return iter([*self.effect1, *self.effect2, *self.effect3 , *self.effect4])
    def __str__(self) -> str:
        return str(list(self))

class StatusEffectB:
    def __init__(self, data: int) -> None:
        self.raw = data
        self.effect1 = StatusEffect1((data >> 16) & 0xFF)
        self.effect2 = StatusEffect2((data >>  8) & 0xFF)
        self.effect3 = StatusEffect3(data & 0xFF)
        #self.effect3 = StatusEffect3((data >>  8) & 0xFF)
    def __iter__(self):
        return iter([*self.effect1, *self.effect2, *self.effect3])
    def __str__(self) -> str:
        return str(list(self))

class MonsterState1(Flag):
    MpMonster=auto()
    UnUsed001=auto()
    HiddenName=auto()
    UnUsed002=auto()
    Man=auto()
    UnUsed003=auto()
    KapCritical=auto()
    UnDead=auto()
    def __iter__(self):
        mapping = {
            MonsterState1.MpMonster:"魔法生物",
            MonsterState1.UnUsed001:"未使用1",
            MonsterState1.HiddenName:"名前非表示",
            MonsterState1.UnUsed002:"未使用2",
            MonsterState1.Man:"人型",
            MonsterState1.UnUsed003:"未使用3",
            MonsterState1.KapCritical:"河童でクリティカル",
            MonsterState1.UnDead:"アンデッド",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class MonsterState2(Flag):
    MpMonster=auto()
    EscapeDifficulty=auto()
    Preemptive=auto()
    NoMeteo=auto()
    UnEscapable=auto()
    UnScan=auto()
    UnSketch=auto()
    UnKnown001=auto()
    UnControl=auto()
    def __iter__(self):
        mapping = {
            MonsterState2.EscapeDifficulty:"逃走難度",
            MonsterState2.Preemptive:"先制",
            MonsterState2.NoMeteo:"メテオストライク無効",
            MonsterState2.UnEscapable:"逃走不可",
            MonsterState2.UnScan:"ライブラ不可",
            MonsterState2.UnSketch:"スケッチ不可",
            MonsterState2.UnKnown001:"不明1",
            MonsterState2.UnControl:"あやつる不可",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class MagicScope(Flag):
    Cursol=auto()
    DirectionSelectable=auto()
    ConstAll=auto()
    ScopeAll=auto()
    UnKnown001=auto()
    ScopeSelectable=auto()
    OnlyMonster=auto()
    Roulette=auto()
    def __iter__(self):
        mapping = {
            MagicScope.Cursol:"コマンド時目標変更可",
            MagicScope.DirectionSelectable:"発動方向変",
            MagicScope.ConstAll:"常に全体",
            MagicScope.ScopeAll:"効果範囲全体",
            MagicScope.UnKnown001:"不明1",
            MagicScope.ScopeSelectable:"効果範囲選択可",
            MagicScope.OnlyMonster:"発動方向敵側",
            MagicScope.Roulette:"ルーレット",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class MagicStatus1(Flag):
    Physic=auto()
    FatalMiss=auto()
    OnlWound=auto()
    UnDeadCure=auto()
    Random=auto()
    IgnoringDefense=auto()
    UnKnown001=auto()
    SpecialMP=auto()
    def __iter__(self):
        mapping = {
            MagicStatus1.Physic:"物理攻撃",
            MagicStatus1.FatalMiss:"即死防御にミス",
            MagicStatus1.OnlWound:"戦闘不能時に効果",
            MagicStatus1.UnDeadCure:"通常回復アンデッドダメージ",
            MagicStatus1.Random:"ランダムターゲット",
            MagicStatus1.IgnoringDefense:"防御無視",
            MagicStatus1.UnKnown001:"不明1",
            MagicStatus1.SpecialMP:"別のデータからＭＰ消費",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))
class MagicStatus2(Flag):
    OnlyDefault=auto()
    UnRefrectable=auto()
    BlueMagic=auto()
    CanRunic=auto()
    TimeMagic=auto()
    DefaultRandom=auto()
    DeleteCharactor=auto()
    MPAttack=auto()
    def __iter__(self):
        mapping = {
            MagicStatus2.OnlyDefault:"通常時使用可",
            MagicStatus2.UnRefrectable:"リフレク反射不可",
            MagicStatus2.BlueMagic:"青魔法",
            MagicStatus2.CanRunic:"魔封剣吸収可",
            MagicStatus2.TimeMagic:"時空魔法",
            MagicStatus2.DefaultRandom:"戦闘不能場合ランダムターゲット",
            MagicStatus2.DeleteCharactor:"使用者戦闘離脱・戦闘不能",
            MagicStatus2.MPAttack:"MPダメージ",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))
class MagicStatus3(Flag):
    UnUsed001=auto()
    UnKnown001=auto()
    ClearStatusEffect=auto()
    FlipStatusEffect=auto()
    UnKnwon002=auto()
    CertaintyHit=auto()
    LevelMagic=auto()
    PercentDamage=auto()
    def __iter__(self):
        mapping = {
            MagicStatus3.UnUsed001:"未使用1",
            MagicStatus3.UnKnown001:"不明1",
            MagicStatus3.ClearStatusEffect:"状態変化解除",
            MagicStatus3.FlipStatusEffect:"状態変化反転",
            MagicStatus3.UnKnwon002:"不明2",
            MagicStatus3.CertaintyHit:"必中",
            MagicStatus3.LevelMagic:"レベル系魔法になる",
            MagicStatus3.PercentDamage:"割合ダメージ攻撃になる",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))


class MagicStatus(Flag):
    Physic=auto()
    FatalMiss=auto()
    OnlWound=auto()
    UnDeadCure=auto()
    Random=auto()
    IgnoringDefense=auto()
    UnKnown001=auto()
    SpecialMP=auto()

    OnlyDefault=auto()
    UnRefrectable=auto()
    BlueMagic=auto()
    CanRunic=auto()
    TimeMagic=auto()
    DefaultRandom=auto()
    DeleteCharactor=auto()
    MPAttack=auto()

    UnUsed001=auto()
    UnKnown002=auto()
    ClearStatusEffect=auto()
    FlipStatusEffect=auto()
    UnKnown003=auto()
    CertaintyHit=auto()
    LevelMagic=auto()
    PercentDamage=auto()
    def __iter__(self):
        mapping = {
            MagicStatus.Physic:"物理攻撃",
            MagicStatus.FatalMiss:"即死耐性で無効",
            MagicStatus.OnlWound:"戦闘不能時に効果",
            MagicStatus.UnDeadCure:"通常回復アンデッドダメージ",
            MagicStatus.Random:"ランダムターゲット",
            MagicStatus.IgnoringDefense:"防御力・魔法防御力を無視",
            MagicStatus.UnKnown001:"不明1",
            MagicStatus.SpecialMP:"別のデータからＭＰ消費",

            MagicStatus.OnlyDefault:"通常時使用可",
            MagicStatus.UnRefrectable:"リフレク反射不可",
            MagicStatus.BlueMagic:"青魔法",
            MagicStatus.CanRunic:"魔封剣吸収可",
            MagicStatus.TimeMagic:"時空魔法",
            MagicStatus.DefaultRandom:"戦闘不能場合ランダムターゲット",
            MagicStatus.DeleteCharactor:"使用者戦闘離脱・戦闘不能",
            MagicStatus.MPAttack:"MPダメージ",

            MagicStatus.UnUsed001:"未使用1?",
            MagicStatus.UnKnown002:"不明2",
            MagicStatus.ClearStatusEffect:"状態変化解除",
            MagicStatus.FlipStatusEffect:"状態変化反転",
            MagicStatus.UnKnown003:"不明3",
            MagicStatus.CertaintyHit:"必中",
            MagicStatus.LevelMagic:"レベル系魔法",
            MagicStatus.PercentDamage:"割合ダメージ",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class Equippable(Flag):
    Terra=auto()
    Locke=auto()
    Cyan=auto()
    Shadow=auto()
    Edogar=auto()
    Sabin=auto()
    Celes=auto()
    Strago=auto()

    Relm=auto()
    Setzer=auto()
    Mog=auto()
    Gau=auto()
    Gogo=auto()
    Umaro=auto()
    Kappa=auto()
    MeritAward=auto()

    def __iter__(self):
        mapping = {
            Equippable.Terra:"ティナ",
            Equippable.Locke:"ロック",
            Equippable.Cyan:"カイエン",
            Equippable.Shadow:"シャドウ",
            Equippable.Edogar:"エドガー",
            Equippable.Sabin:"マッシュ",
            Equippable.Celes:"セリス",
            Equippable.Strago:"ストラゴス",

            Equippable.Relm:"リルム",
            Equippable.Setzer:"セッツァー",
            Equippable.Mog:"モグ",
            Equippable.Gau:"ガウ",
            Equippable.Gogo:"ゴゴ",
            Equippable.Umaro:"ウーマロ",
            Equippable.Kappa:"カッパ時効果変化",
            Equippable.MeritAward:"くんしょう",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))

class EquipEffect(Flag):
    UnEncount=auto()
    NoEncount=auto()
    Unused001=auto()
    Unused002=auto()
    Unused003=auto()
    CanDash=auto()
    Unused004=auto()
    WalkHeal=auto()

    AttackUp=auto()
    MagicAttackUp=auto()
    HPUP2=auto()
    HPUP3=auto()
    HPUP1=auto()
    MPUP2=auto()
    MPUP3=auto()
    MPUP1=auto()

    FirstAttackUp=auto()
    UnBackAttack=auto()
    Jump=auto()
    XMagic=auto()
    Control=auto()
    GPRain=auto()
    Capture=auto()
    ContinuousJump=auto()

    StealUp=auto()
    DoubleEarrings=auto()
    SketchUp=auto()
    ControlUp=auto()
    CertaintyHit=auto()
    HalfMP=auto()
    MP1=auto()
    VigorUp=auto()

    XFight=auto()
    Counter=auto()
    UnKnown001=auto()
    DoubleHand=auto()
    TwoWay=auto()
    AllEquip=auto()
    Cover=auto()
    Unused005=auto()

    NearFatalShell=auto()
    NearFatalSafe=auto()
    Unused006=auto()
    DoubleExp=auto()
    DoubleGil=auto()
    Unused007=auto()
    Unused008=auto()
    BeUnDead=auto()

    UnKnown002=auto()
    SwdTech=auto()
    Unused009=auto()
    HealHP=auto()
    HealMP=auto()
    CanBack=auto()
    CanDoubleHand=auto()
    CanRunic=auto()



    def __iter__(self):
        mapping = {
            EquipEffect.UnEncount:"エンカウント率低下",
            EquipEffect.NoEncount:"エンカウントなし",
            EquipEffect.Unused001:"未使用1",
            EquipEffect.Unused002:"未使用2",
            EquipEffect.Unused003:"未使用3",
            EquipEffect.CanDash:"ダッシュ可",
            EquipEffect.Unused004:"未使用4",
            EquipEffect.WalkHeal:"歩くとＨＰ回復",

            EquipEffect.AttackUp:"物理攻撃25%上昇",
            EquipEffect.MagicAttackUp:"魔法攻撃25%上昇",
            EquipEffect.HPUP2:"最大ＨＰ25%上昇",
            EquipEffect.HPUP3:"最大ＨＰ50%上昇",
            EquipEffect.HPUP1:"最大ＨＰ12.5%上昇",
            EquipEffect.MPUP2:"最大ＭＰ25%上昇",
            EquipEffect.MPUP3:"最大ＭＰ50%上昇",
            EquipEffect.MPUP1:"最大ＭＰ12.5%上昇",

            EquipEffect.FirstAttackUp:"先制攻撃率アップ",
            EquipEffect.UnBackAttack:"バックアタック・挟み撃ち回避",
            EquipEffect.Jump:"「たたかう」が「ジャンプ」",
            EquipEffect.XMagic:"「まほう」が「れんぞくま」",
            EquipEffect.Control:"「スケッチ」が「あやつる」",
            EquipEffect.GPRain:"「スロット」が「ぜになげ」",
            EquipEffect.Capture:"「ぬすむ」が「ぶんどる」",
            EquipEffect.ContinuousJump:"連続ジャンプ可",

            EquipEffect.StealUp:"「ぬすむ」成功率アップ",
            EquipEffect.DoubleEarrings:"使用禁止（イヤリング相乗で使用）",
            EquipEffect.SketchUp:"「スケッチ」成功率アップ",
            EquipEffect.ControlUp:"「あやつる」成功率アップ",
            EquipEffect.CertaintyHit:"物理攻撃必中",
            EquipEffect.HalfMP:"消費ＭＰ半減",
            EquipEffect.MP1:"消費ＭＰ１",
            EquipEffect.VigorUp:"力50%アップ",

            EquipEffect.XFight:"「みだれうち」可",
            EquipEffect.Counter:"「カウンター」可",
            EquipEffect.UnKnown001:"不明1",
            EquipEffect.DoubleHand:"「りょうてもち」可",
            EquipEffect.TwoWay:"「にとうりゅう」可",
            EquipEffect.AllEquip:"すべての武器装備可",
            EquipEffect.Cover:"「かばう」可",
            EquipEffect.Unused005:"未使用5",

            EquipEffect.NearFatalShell:"瀕死時「シェル」",
            EquipEffect.NearFatalSafe:"瀕死時「プロテス」",
            EquipEffect.Unused006:"未使用6",
            EquipEffect.DoubleExp:"獲得経験値２倍",
            EquipEffect.DoubleGil:"獲得ギル２倍",
            EquipEffect.Unused007:"未使用7",
            EquipEffect.Unused008:"未使用8",
            EquipEffect.BeUnDead:"アンデッド化",

            EquipEffect.UnKnown002:"不明2",
            EquipEffect.SwdTech:"必殺剣可",
            EquipEffect.Unused009:"未使用9",
            EquipEffect.HealHP:"HP回復",
            EquipEffect.HealMP:"MP回復",
            EquipEffect.CanBack:"後列可",
            EquipEffect.CanDoubleHand:"両手持ち可",
            EquipEffect.CanRunic:"魔封剣可",
        }
        return iter([symbol for elem, symbol in mapping.items() if self & elem])
    def __str__(self) -> str:
        return str(list(self))